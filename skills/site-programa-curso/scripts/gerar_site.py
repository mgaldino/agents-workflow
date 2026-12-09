"""Gere um site estático a partir dos dados de um programa de curso."""

import argparse
import json
import re
import shutil
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "site"
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MARKER = "// Gerado por site-programa-curso.\n"


def string(record, key, required=False):
    if key not in record and not required:
        return None
    value = record.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Campo {key!r} deve conter texto.")
    return value


def items(record, key):
    values = record.get(key, [])
    if not isinstance(values, list):
        raise ValueError(f"Campo {key!r} deve ser uma lista.")
    return values


def records(record, key):
    values = items(record, key)
    if any(not isinstance(item, dict) for item in values):
        raise ValueError(f"Cada item de {key!r} deve ser um objeto.")
    return values


def index(record, key):
    by_id = {}
    for item in records(record, key):
        identifier = string(item, "id", required=True)
        if not IDENTIFIER.fullmatch(identifier) or identifier in by_id:
            raise ValueError(f"ID inválido ou repetido em {key}: {identifier}")
        string(item, "titulo", required=True)
        by_id[identifier] = item
    return by_id


def check_choice(record, key, choices, required=False):
    value = string(record, key, required)
    if value is not None and value not in choices:
        options = ", ".join(choices)
        raise ValueError(f"{key!r} deve ser {options}. Recebido: {value!r}.")


def check_url(item):
    url = string(item, "url")
    if url is None:
        return
    if url != url.strip() or "\\" in url or any(ord(char) < 32 for char in url):
        raise ValueError(f"Endereço inválido: {url!r}")
    parsed = urlsplit(url)
    if parsed.scheme:
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"Endereço Web inválido: {url!r}")
        return
    if parsed.netloc or not parsed.path or parsed.path.startswith("/") or ".." in parsed.path.split("/"):
        raise ValueError(f"Use um endereço Web ou arquivo relativo à pasta do site: {url!r}")


def check_date(item, required=False):
    value = string(item, "data", required)
    if value is not None:
        parsed = date.fromisoformat(value)
        if parsed.isoformat() != value:
            raise ValueError(f"Use uma data no formato AAAA-MM-DD: {value!r}")


def check_refs(owner, key, targets):
    for ref in records(owner, key):
        identifier = string(ref, "id", required=True)
        if identifier not in targets:
            raise ValueError(f"Referência inexistente em {key}: {identifier}")
        string(ref, "trecho")
        if key == "leituras":
            check_choice(ref, "tipo", ("obrigatoria", "complementar"))


def check_suggestion(record):
    if "sugestao" in record and not isinstance(record["sugestao"], bool):
        raise ValueError("'sugestao' deve ser true ou false.")


def check_sections(sections, sources):
    for section in sections:
        string(section, "titulo", required=True)
        paragraphs = items(section, "itens")
        if not paragraphs or any(not isinstance(text, str) or not text.strip() for text in paragraphs):
            raise ValueError(f"Inclua ao menos um parágrafo em {section['titulo']!r}.")
        check_refs(section, "fontes", sources)
        check_suggestion(section)


def check_graph(nodes):
    validated = set()
    visiting = set()

    def visit(identifier):
        if identifier in validated:
            return
        if identifier in visiting:
            raise ValueError(f"O mapa contém um ciclo que passa por {identifier}.")
        visiting.add(identifier)
        used = set()
        for dependency in records(nodes[identifier], "depende_de"):
            target = string(dependency, "id", required=True)
            if target not in nodes or target in used:
                raise ValueError(f"Dependência inexistente ou repetida em {identifier}: {target}.")
            used.add(target)
            check_choice(dependency, "tipo", ("requisito", "preparacao"), required=True)
            string(dependency, "motivo", required=True)
            visit(target)
        visiting.remove(identifier)
        validated.add(identifier)

    for identifier in nodes:
        visit(identifier)


def validate(data):
    if not isinstance(data, dict) or not isinstance(data.get("curso"), dict):
        raise ValueError("O JSON deve conter um objeto 'curso'.")
    course = data["curso"]
    for key in ("titulo", "codigo", "nome_curto", "periodo", "situacao", "resumo", "horario"):
        string(course, key, required=(key == "titulo"))
    check_choice(course, "idioma", ("pt-BR", "en"))
    if "ensino_url" in course:
        check_url({"url": course["ensino_url"]})

    lessons = index(data, "aulas")
    if not lessons:
        raise ValueError("Inclua ao menos uma aula ou unidade do programa.")
    readings = index(data, "leituras")
    sources = index(data, "fontes")
    principal = string(course, "fonte_principal")
    if principal and principal not in sources:
        raise ValueError(f"Fonte principal inexistente: {principal}")
    for reading in readings.values():
        string(reading, "referencia")
        check_url(reading)
    for source in sources.values():
        string(source, "versao")
        check_url(source)

    nodes = dict(lessons)
    for lesson in lessons.values():
        check_date(lesson)
        for identifier, topic in index(lesson, "topicos").items():
            if identifier in nodes:
                raise ValueError(f"ID repetido entre aulas e tópicos: {identifier}")
            nodes[identifier] = topic
    for node in nodes.values():
        string(node, "rotulo")
        string(node, "resumo")
        check_refs(node, "leituras", readings)
        check_refs(node, "fontes", sources)
        check_sections(records(node, "secoes"), sources)
        check_suggestion(node)
    check_graph(nodes)

    tracks = records(data, "trilhas")
    seen = set()
    for track in tracks:
        string(track, "titulo", required=True)
        track_lessons = items(track, "aulas")
        if not track_lessons:
            raise ValueError(f"Trilha sem aulas: {track['titulo']}")
        for lesson in track_lessons:
            if not isinstance(lesson, str) or lesson not in lessons or lesson in seen:
                raise ValueError(f"Aula inexistente ou repetida nas trilhas: {lesson!r}")
            seen.add(lesson)
    if tracks and seen != set(lessons):
        raise ValueError(f"Aulas fora das trilhas: {', '.join(sorted(set(lessons) - seen))}.")

    check_sections(records(data, "programa"), sources)
    for event in records(data, "agenda"):
        string(event, "titulo", required=True)
        string(event, "resumo")
        check_date(event, required=True)
    for activity in records(data, "pratica"):
        string(activity, "titulo", required=True)
        string(activity, "texto", required=True)
        string(activity, "solucao")
        lesson_id = string(activity, "aula")
        if lesson_id and lesson_id not in lessons:
            raise ValueError(f"Aula da atividade de prática não encontrada: {lesson_id}")
        check_url(activity)
        check_refs(activity, "fontes", sources)
        check_suggestion(activity)


def generate(data, destination, only_data):
    payload = MARKER + "const CURSO = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    if only_data:
        published_data = destination / "curso.js"
        if not published_data.is_file() or not published_data.read_text(encoding="utf-8").startswith(MARKER):
            raise ValueError(f"Site de curso não encontrado em {destination}.")
        with TemporaryDirectory(dir=destination) as temporary:
            current = Path(temporary) / "curso.js"
            current.write_text(payload, encoding="utf-8")
            current.replace(published_data)
        return

    if destination.exists():
        raise ValueError(f"O destino já existe: {destination}. Escolha outra pasta ou use --somente-dados.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as temporary:
        staged = Path(temporary) / "site"
        shutil.copytree(TEMPLATE, staged)
        (staged / "curso.js").write_text(payload, encoding="utf-8")
        staged.rename(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json", type=Path)
    parser.add_argument("destino", type=Path, nargs="?")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--validar", action="store_true")
    mode.add_argument("--somente-dados", action="store_true")
    args = parser.parse_args()
    if not args.validar and args.destino is None:
        parser.error("Informe a pasta de destino ou use --validar.")
    try:
        data = json.loads(args.json.read_text(encoding="utf-8"))
        validate(data)
        if not args.validar:
            generate(data, args.destino, args.somente_dados)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    if args.validar:
        print(f"Dados válidos. {len(data['aulas'])} aulas ou unidades.")
    else:
        print((args.destino / "index.html").resolve())


if __name__ == "__main__":
    main()
