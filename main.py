"""Perplexity mock — one-file FastHTML prototype.

Mock answer protocol: AnswerRequested -> SourcesResolved -> Answer.
Scandinavian design tokens. Mock data only.

Run: python main.py
"""

from dataclasses import dataclass

from fasthtml.common import *

_STYLE = """
html { font-size: 16px; }
body { margin: 0; background: #ffffff; color: rgb(0 0 0 / 100%); font-family: -apple-system, BlinkMacSystemFont, "Inter Variable", "Inter", "Segoe UI", Roboto, sans-serif; font-size: 16px; line-height: 1.6; -webkit-font-smoothing: antialiased; }
*, *::before, *::after { box-sizing: border-box; }
h1, h2, h3, h4, h5, h6 { font-weight: 500; line-height: 1.15; margin: 0; }
p { margin: 0 0 20px; }
ul { list-style: none; margin: 0; padding: 0; }
a { color: rgb(0 0 0 / 100%); }
::selection { background: rgb(0 0 0 / 12%); }
:focus-visible { outline: 2px solid rgb(0 0 0 / 100%); outline-offset: 2px; }
.page { max-width: 42rem; margin: 0 auto; padding: 48px 20px 96px; }
.masthead { margin-bottom: 96px; }
.brand { font-size: 15px; font-weight: 500; }
.hero { margin-bottom: 56px; }
.composer { display: flex; align-items: center; gap: 8px; border: 1px solid rgb(0 0 0 / 10%); border-radius: 8px; padding: 6px; }
.composer-input { flex: 1; min-width: 0; height: 40px; border: 0; background: transparent; font: inherit; color: inherit; padding: 0 8px; }
.composer-input:focus { outline: 2px solid rgb(0 0 0 / 100%); outline-offset: 2px; }
.composer-btn { height: 40px; padding: 0 20px; border: 0; border-radius: 8px; background: #000; color: #fff; font-size: 14px; font-weight: 500; cursor: pointer; }
.spinner { width: 20px; height: 20px; border-radius: 50%; border: 2px solid rgb(0 0 0 / 10%); border-top-color: #000; opacity: 0; transition: opacity 150ms ease-out; animation: spin 600ms linear infinite; }
.htmx-request .htmx-indicator, .htmx-request.htmx-indicator { opacity: 1; }
@keyframes spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .spinner { animation: none; } }
.answer { margin-top: 56px; }
.answer p { margin: 0 0 20px; font-size: 16px; line-height: 1.6; }
.answer p:last-child { margin-bottom: 0; }
.answer-empty { color: rgb(0 0 0 / 64%); margin: 0; }
.sources { margin-top: 40px; }
.sources h3 { font-size: 14px; font-weight: 500; margin: 0 0 16px; }
.sources ul { margin: 0; padding: 0; }
.sources li + li { border-top: 1px solid rgb(0 0 0 / 10%); padding-top: 12px; margin-top: 12px; }
.src-title { font-size: 15px; }
.src-pub { display: block; font-size: 13px; color: rgb(0 0 0 / 64%); margin-top: 2px; }
.followups { margin-top: 40px; display: flex; flex-wrap: wrap; gap: 8px; }
.chip { display: inline-block; border: 1px solid rgb(0 0 0 / 18%); border-radius: 999px; padding: 8px 16px; font-size: 14px; font-weight: 500; color: rgb(0 0 0 / 100%); background: #ffffff; cursor: pointer; }
.chip:hover { background: rgb(0 0 0 / 5%); }
"""

@dataclass(frozen=True)
class AnswerRequested:
    query: str = ""

@dataclass(frozen=True)
class Source:
    title: str
    url: str
    publisher: str

@dataclass(frozen=True)
class Answer:
    answer: str
    sources: tuple[Source, ...]
    followups: tuple[str, ...]

_ANSWERS: dict[str, Answer] = {
    "designing data intensive applications": Answer(
        answer=(
            "The book treats a data system as several independent services: the database, the queue, the cache, the search index. "
            "Each can be scaled, backed up, and deployed on its own schedule, which is what keeps a large system operable.\n\n"
            "Reliability comes from asynchronous decoupling, explicit replication, and making state transitions explicit rather than implicit. "
            "The mock models that as one event, one handler, one resolved answer."
        ),
        sources=(
            Source("Designing Data-Intensive Applications", "https://dataintensive.net", "Martin Kleppmann"),
            Source("Turning the Database Inside Out", "https://dataintensive.net/blog/turning-the-database-inside-out/", "Martin Kleppmann"),
            Source("Database Ownership", "https://microservices.io/patterns/data/database-ownership.html", "Microservices.io"),
        ),
        followups=("How do queues change the architecture?", "What is the outbox pattern?"),
    ),
    "model context protocol": Answer(
        answer=(
            "The Model Context Protocol wires model hosts to tools over stdio and HTTP. "
            "A client spawns a server, the server exposes tools, prompts, and resources, and the host mediates model access."
        ),
        sources=(
            Source("Model Context Protocol", "https://modelcontextprotocol.io", "Anthropic"),
            Source("MCP Specification", "https://spec.modelcontextprotocol.io", "MCP Project"),
        ),
        followups=("How do servers scale?", "What is the host mediation model?"),
    ),
    "notion": Answer(
        answer=(
            "The mock treats Notion as an append-only sync problem. "
            "Pages and blocks move between devices through a sync engine that converges writes per block and surfaces conflicts instead of silently overwriting them."
        ),
        sources=(
            Source("Notion Engineering", "https://www.notion.so/blog", "Notion"),
            Source("Sync Engines", "https://www.notion.so/blog/sync", "Notion"),
        ),
        followups=("How does offline editing converge?", "What is the CRDT strategy?"),
    ),
    "perplexity": Answer(
        answer=(
            "The mock treats an answer as a pipeline: retrieve candidate sources, rank them, synthesize, cite. "
            "Each stage is an event in the mock protocol, so swapping the synthesis step is a seam, not a rewrite."
        ),
        sources=(
            Source("Perplexity", "https://www.perplexity.ai", "Perplexity"),
            Source("Answer Pipeline", "https://www.perplexity.ai/answer", "Perplexity"),
        ),
        followups=("How does retrieval scale?", "What is the citation format?"),
    ),
    "quantum computing": Answer(
        answer=(
            "Fault tolerance in quantum computing rests on error correction. "
            "Physical qubits are noisy, so logical qubits are encoded across many physical qubits, with syndrome measurements detecting drift without collapsing the encoded state."
        ),
        sources=(
            Source("Quantum Error Correction", "https://errorcorrection.net", "QEC Research"),
            Source("Surface Codes", "https://surfacecodes.net", "QEC Research"),
        ),
        followups=("What is a logical qubit?", "How are thresholds measured?"),
    ),
}

_FALLBACK: Answer = Answer(
    answer="No canned mock answer matched this query. The mock protocol resolved an empty sources bundle and returned the fallback.",
    sources=(Source("Mock Fallback", "https://example.com/mock", "Mock"),),
    followups=("How does the pipeline work?",),
)


def _normalize(query: str) -> str:
    return " ".join(query.lower().split())


def resolve(answer_requested: AnswerRequested) -> Answer:
    return _ANSWERS.get(_normalize(answer_requested.query), _FALLBACK)


def _answer_fragment(ans: Answer) -> Div:
    paras = [P(piece.strip()) for piece in ans.answer.split("\n\n") if piece.strip()]
    sources = [
        Li(A(Span(s.title, cls="src-title"), Span(" — " + s.publisher, cls="src-pub"), href=s.url))
        for s in ans.sources
    ]
    followup_forms = [
        Form(
            Input(type="hidden", name="query", value=f),
            Button(f, type="submit", cls="chip"),
            hx_post="/search",
            hx_target="#answer",
            hx_swap="outerHTML",
        )
        for f in ans.followups
    ]
    return Div(
        *paras,
        Div(H3("Sources"), Ul(*sources), cls="sources"),
        Div(*followup_forms, cls="followups"),
        id="answer",
        cls="answer",
    )


app, rt = fast_app(
    pico=False,
    hdrs=(Style(_STYLE),),
    htmlkw={"lang": "en"},
    title="Perplexity",
)


@rt("/")
def get():
    return Main(
        Header(Span("perplexity", cls="brand"), cls="masthead"),
        Section(
            Form(
                Input(cls="composer-input", type="text", name="query", placeholder="Ask anything", required=True, autocomplete="off"),
                Button("Ask", type="submit", cls="composer-btn"),
                Div(id="spinner", cls="spinner htmx-indicator"),
                cls="composer",
                hx_post="/search",
                hx_target="#answer",
                hx_swap="outerHTML",
                hx_indicator="#spinner",
            ),
            cls="hero",
        ),
        Div(P("Ask a question. The answer will cite sources.", cls="answer-empty"), id="answer"),
    )


@rt("/search")
def post(answer_requested: AnswerRequested) -> Div:
    return _answer_fragment(resolve(answer_requested))


if __name__ == "__main__":
    serve(port=8080, reload=False)
