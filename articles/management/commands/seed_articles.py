"""Importa o conteudo que estava hardcoded no app Flutter.

Origem: app/lib/src/features/education/education_screen.dart (const _articles).
Converte a mini-markdown usada la (`**Titulo**` de linha inteira e `- ` de item)
para o HTML que o CKEditor 5 produz, para o app passar a ler tudo da API.
"""

import re

from django.core.management.base import BaseCommand
from django.db import transaction

from articles.models import Article, Category

CATEGORIES = [
    ('Saude intima', 'health', 1),
    ('Ciclo menstrual', 'healing', 2),
    ('Rastreamento', 'shield', 3),
    ('Saude emocional', 'psychology', 4),
    ('Apoio e direitos', 'support', 5),
    ('Fases da vida', 'spa', 6),
]

ARTICLES = [
    {
        'title': 'Corrimento vaginal: quando se preocupar?',
        'summary': 'Aprenda a identificar sinais de normalidade e alertas.',
        'category': 'Saude intima',
        'content': (
            'O corrimento vaginal e uma secrecao natural produzida pelo organismo da mulher. '
            'O corrimento normal geralmente e transparente ou esbranquicado, sem odor forte e sem causar coceira.\n'
            '**Sinais de alerta:**\n'
            '- Cor amarelada, esverdeada ou acinzentada\n'
            '- Odor forte ou desagradavel (semelhante a peixe)\n'
            '- Coceira, ardencia ou irritacao na regiao\n'
            '- Consistencia diferente do habitual\n'
            'Esses sinais podem indicar infeccoes como candidiase, vaginose bacteriana ou ISTs. '
            'Procure a UBS para avaliacao e tratamento adequados.'
        ),
    },
    {
        'title': 'Colica e dor pelvica',
        'summary': 'O que e normal e quando buscar ajuda.',
        'category': 'Ciclo menstrual',
        'content': (
            'A colica menstrual (dismenorreia) e uma dor na regiao abdominal inferior que ocorre antes ou durante a menstruacao.\n'
            '**O que pode aliviar:**\n'
            '- Compressa quente na barriga\n'
            '- Exercicios leves (caminhada, yoga)\n'
            '- Analgesicos indicados pelo medico\n'
            '- Alimentacao equilibrada\n'
            '**Quando procurar a UBS:**\n'
            '- Dor muito intensa que impede atividades diarias\n'
            '- Dor fora do periodo menstrual\n'
            '- Dor que piora com o tempo\n'
            'Dor pelvica persistente pode indicar endometriose ou outras condicoes que precisam de avaliacao medica.'
        ),
    },
    {
        'title': 'Atraso menstrual: o que pode causar?',
        'summary': 'Entenda as causas alem da gravidez.',
        'category': 'Ciclo menstrual',
        'content': (
            'O atraso menstrual pode ter diversas causas alem da gravidez:\n'
            '- **Estresse**: um dos fatores mais comuns\n'
            '- **Mudancas de peso**: ganho ou perda brusca de peso\n'
            '- **Exercicio intenso**: atletas de alta performance\n'
            '- **Alteracoes hormonais**: SOP, tireoide\n'
            '- **Uso de anticoncepcionais**: especialmente apos parar\n'
            'Se o atraso for superior a 5-7 dias, faca um teste de gravidez. '
            'Independentemente do resultado, procure a UBS para orientacao.'
        ),
    },
    {
        'title': 'Prevencao do cancer de mama',
        'summary': 'Como fazer o autoexame e quando fazer mamografia.',
        'category': 'Rastreamento',
        'content': (
            'O cancer de mama e o mais comum entre mulheres no Brasil. '
            'A deteccao precoce aumenta muito as chances de cura.\n'
            '**Autoexame mensal:**\n'
            'Realize apos a menstruacao. Observe qualquer nodulo, alteracao na pele, '
            'saida de liquido pelo mamilo ou assimetria.\n'
            '**Mamografia:**\n'
            '- Anual a partir dos 40 anos (ou conforme orientacao medica)\n'
            '- A partir dos 35 para quem tem historico familiar\n'
            'Procure a UBS para solicitar a mamografia pelo SUS.'
        ),
    },
    {
        'title': 'Prevencao do cancer de colo do utero',
        'summary': 'Vacina HPV, Papanicolau e cuidados preventivos.',
        'category': 'Rastreamento',
        'content': (
            'O cancer de colo do utero e causado principalmente pelo HPV (papilomavirus humano) '
            'e e altamente prevenivel.\n'
            '**Prevencao:**\n'
            '- **Vacina HPV**: disponivel no SUS para meninas de 9 a 14 anos e meninos de 11 a 14 anos\n'
            '- **Papanicolau**: exame preventivo indicado a partir dos 25 anos, anualmente nos dois primeiros anos e depois a cada 3 anos\n'
            '- Uso de preservativo em todas as relacoes sexuais\n'
            'Agende seu Papanicolau na UBS. O exame e gratuito pelo SUS.'
        ),
    },
    {
        'title': 'Violencia contra a mulher',
        'summary': 'Reconheca, busque ajuda e conheca seus direitos.',
        'category': 'Apoio e direitos',
        'content': (
            'A violencia contra a mulher e um problema de saude publica. '
            'Ela pode ser fisica, psicologica, sexual, patrimonial ou moral.\n'
            '**Sinais de relacionamento abusivo:**\n'
            '- Controle excessivo sobre roupas, amigos, saidas\n'
            '- Xingamentos, humilhacoes e ameacas\n'
            '- Ciume exagerado\n'
            '- Impedimento de trabalhar ou estudar\n'
            '**Onde buscar ajuda:**\n'
            '- **Ligue 180**: Central de Atendimento a Mulher (24h)\n'
            '- **Ligue 190**: Policia Militar\n'
            '- CRAM, DEAM, Casas-abrigo\n'
            '- UBS: acolhimento e encaminhamentos\n'
            'Voce nao esta sozinha. Peca ajuda.'
        ),
    },
    {
        'title': 'TPM e alteracoes emocionais',
        'summary': 'Como lidar com a tensao pre-menstrual.',
        'category': 'Saude emocional',
        'content': (
            'A Tensao Pre-Menstrual (TPM) ocorre nos dias que antecedem a menstruacao '
            'devido a alteracoes hormonais.\n'
            '**Sintomas comuns:**\n'
            '- Irritabilidade, ansiedade ou tristeza\n'
            '- Inchaco abdominal\n'
            '- Sensibilidade nas mamas\n'
            '- Colica, dor de cabeca, fadiga\n'
            '- Desejo por alimentos especificos\n'
            '**Como aliviar:**\n'
            '- Pratique atividade fisica regularmente\n'
            '- Reduza cafeina, sal e acucar nos dias antes\n'
            '- Durma bem e pratique tecnicas de relaxamento\n'
            '- Converse com seu medico sobre opcoes de tratamento'
        ),
    },
    {
        'title': 'Climaterio e menopausa',
        'summary': 'Entenda essa fase e como cuidar da sua saude.',
        'category': 'Fases da vida',
        'content': (
            'O climaterio e a fase de transicao entre o periodo reprodutivo e o nao reprodutivo. '
            'A menopausa e a ultima menstruacao, confirmada apos 12 meses sem menstruar.\n'
            '**Sintomas comuns:**\n'
            '- Ondas de calor (fogachos)\n'
            '- Suores noturnos\n'
            '- Ressecamento vaginal\n'
            '- Alteracoes de humor\n'
            '- Dificuldade para dormir\n'
            '**Cuidados importantes:**\n'
            '- Manter atividade fisica\n'
            '- Alimentacao rica em calcio e vitamina D\n'
            '- Acompanhamento medico regular\n'
            '- Conversar com o medico sobre terapia hormonal\n'
            'Procure a UBS para orientacao e acompanhamento.'
        ),
    },
]


def inline_bold(text):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)


def to_html(raw):
    """Converte a mini-markdown do app em HTML no formato do CKEditor 5."""
    html = []
    bullets = []

    def flush_bullets():
        if bullets:
            items = ''.join(f'<li>{inline_bold(b)}</li>' for b in bullets)
            html.append(f'<ul>{items}</ul>')
            bullets.clear()

    for line in raw.split('\n'):
        line = line.strip()
        if not line:
            continue
        if line.startswith('- '):
            bullets.append(line[2:])
            continue
        flush_bullets()
        if line.startswith('**') and line.endswith('**') and line.count('**') == 2:
            html.append(f'<h3>{line.strip("*")}</h3>')
        else:
            html.append(f'<p>{inline_bold(line)}</p>')
    flush_bullets()
    return ''.join(html)


class Command(BaseCommand):
    help = 'Cria as categorias e os 8 artigos que estavam hardcoded no app Flutter.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--reset',
            action='store_true',
            help='Apaga os artigos existentes antes de importar.',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options['reset']:
            count = Article.objects.count()
            Article.objects.all().delete()
            self.stdout.write(self.style.WARNING(f'{count} artigo(s) removido(s).'))

        categories = {}
        for name, icon, order in CATEGORIES:
            category, created = Category.objects.get_or_create(
                name=name,
                defaults={'icon': icon, 'order': order},
            )
            categories[name] = category
            if created:
                self.stdout.write(f'  categoria criada: {name}')

        created_count = 0
        skipped_count = 0
        for data in ARTICLES:
            if Article.objects.filter(title=data['title']).exists():
                skipped_count += 1
                continue
            Article.objects.create(
                title=data['title'],
                summary=data['summary'],
                content=to_html(data['content']),
                category=categories[data['category']],
                status=Article.Status.PUBLISHED,
            )
            created_count += 1
            self.stdout.write(f'  artigo criado: {data["title"]}')

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed concluido: {created_count} criado(s), {skipped_count} ja existia(m). '
                f'Total no banco: {Article.objects.count()}.'
            )
        )
