#!/usr/bin/env python3
"""
Meeting Insight Agent
Powered by Anthropic Claude

Usage:
  python agent.py                          # interactive mode
  python agent.py --transcript file.txt   # load transcript from file
  python agent.py --output report.md      # save report to file
  python agent.py --skip-preview          # skip Phase 2, go straight to output
  python agent.py --model claude-sonnet-4-6
"""

import argparse
import os
import sys
from pathlib import Path

import anthropic
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt
from rich.rule import Rule
from rich.spinner import Spinner
from rich.live import Live

# ── Bootstrap ──────────────────────────────────────────────────────────────────

load_dotenv()
console = Console()

SCRIPT_DIR = Path(__file__).parent
SYSTEM_PROMPT_PATH = SCRIPT_DIR / "CLAUDE.md"
DEFAULT_MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 8192


# ── Helpers ────────────────────────────────────────────────────────────────────

def load_system_prompt() -> str:
    """Load CLAUDE.md as the system prompt."""
    if not SYSTEM_PROMPT_PATH.exists():
        console.print(
            f"[bold red]❌ Không tìm thấy CLAUDE.md tại {SYSTEM_PROMPT_PATH}[/bold red]"
        )
        sys.exit(1)
    return SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")


def stream_response(
    client: anthropic.Anthropic,
    messages: list[dict],
    system: str,
    model: str,
) -> str:
    """Stream Claude response and return the full text."""
    full_text = ""
    with client.messages.stream(
        model=model,
        max_tokens=MAX_TOKENS,
        system=system,
        messages=messages,
    ) as stream:
        for text in stream.text_stream:
            console.print(text, end="", markup=False)
            full_text += text
    console.print()  # newline after stream
    return full_text


def print_header():
    console.print(
        Panel.fit(
            "[bold cyan]🎙️  Meeting Insight Agent[/bold cyan]\n"
            "[dim]Powered by Anthropic Claude[/dim]",
            border_style="cyan",
        )
    )
    console.print()


def print_phase(phase: int, title: str):
    console.print()
    console.print(Rule(f"[bold yellow]Giai đoạn {phase} — {title}[/bold yellow]"))
    console.print()


def collect_transcript(transcript_path: str | None) -> str:
    """Get transcript text from file or interactive input."""
    if transcript_path:
        path = Path(transcript_path)
        if not path.exists():
            console.print(f"[red]Không tìm thấy file: {transcript_path}[/red]")
            sys.exit(1)
        console.print(f"[green]✓ Đã load transcript từ:[/green] {path.resolve()}")
        return path.read_text(encoding="utf-8")

    console.print(
        Panel(
            "[bold]Dán transcript vào đây[/bold]\n"
            "[dim]Paste xong, nhấn Enter → gõ END → Enter để kết thúc.[/dim]",
            border_style="blue",
        )
    )
    lines = []
    while True:
        try:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)
        except EOFError:
            break
    return "\n".join(lines)


def collect_metadata() -> str:
    """Interactively collect meeting metadata."""
    console.print(
        Panel(
            "[bold]Metadata cuộc họp[/bold] [dim](bỏ qua bằng Enter)[/dim]",
            border_style="blue",
        )
    )
    fields = {
        "Tên cuộc họp": "",
        "Ngày họp": "",
        "Người tham dự (Tên – Chức danh, mỗi người cách nhau dấu /)": "",
        "Agenda / chủ đề chính": "",
        "Glossary thuật ngữ nội bộ": "",
        "Context dự án": "",
    }
    for label in fields:
        value = Prompt.ask(f"  [cyan]{label}[/cyan]", default="")
        fields[label] = value

    lines = ["=== MEETING METADATA ==="]
    for label, value in fields.items():
        if value:
            lines.append(f"{label}: {value}")
    return "\n".join(lines)


def save_output(text: str, output_path: str):
    """Save report markdown to file."""
    path = Path(output_path)
    path.write_text(text, encoding="utf-8")
    console.print(f"\n[green]✓ Báo cáo đã lưu tại:[/green] {path.resolve()}")


# ── Main agent loop ─────────────────────────────────────────────────────────────

def run_agent(
    client: anthropic.Anthropic,
    system: str,
    transcript: str,
    metadata: str,
    model: str,
    skip_preview: bool,
    output_path: str | None,
):
    """Run the 3-phase Meeting Insight Agent."""

    messages: list[dict] = []
    report_text = ""

    # ── Phase 1 + 2: Transcript Cleaner → Preview ─────────────────────────────
    print_phase(1, "Làm sạch Transcript")

    user_content = f"""{metadata}

=== TRANSCRIPT ===
{transcript}

---
Hãy thực hiện Phần A (Transcript Cleaner) trước: đánh giá và làm sạch transcript trên.
Sau đó chuyển sang Phần B (Meeting Insight Agent) — bắt đầu bằng Giai đoạn 1 (nội bộ)
rồi Giai đoạn 2 (preview).
{"Lưu ý: người dùng nói 'xuất luôn' — bỏ qua Giai đoạn 2 và xuất thẳng báo cáo hoàn chỉnh." if skip_preview else ""}
"""

    messages.append({"role": "user", "content": user_content})

    console.print("[dim]Đang phân tích transcript...[/dim]")
    console.print()

    response_text = stream_response(client, messages, system, model)
    messages.append({"role": "assistant", "content": response_text})

    # ── Interactive loop (Phase 2 / Phase 3) ──────────────────────────────────
    if not skip_preview:
        print_phase(2, "Trao đổi & Xác nhận")
        console.print(
            "[dim]Gõ phản hồi hoặc xác nhận. Gõ 'xuất luôn' để bỏ qua preview.[/dim]"
        )
        console.print(
            "[dim]Gõ 'lưu' để lưu báo cáo hiện tại. Gõ 'thoát' để kết thúc.[/dim]"
        )
        console.print()

        while True:
            user_input = Prompt.ask("[bold green]Bạn[/bold green]").strip()

            if not user_input:
                continue

            if user_input.lower() in ("thoát", "exit", "quit"):
                console.print("[dim]Kết thúc phiên.[/dim]")
                break

            if user_input.lower() == "lưu" and output_path:
                save_output(report_text or response_text, output_path)
                continue

            messages.append({"role": "user", "content": user_input})
            console.print()
            response_text = stream_response(client, messages, system, model)
            messages.append({"role": "assistant", "content": response_text})

            # Track the latest response as report text
            report_text = response_text

            # Check if we should offer to save
            if output_path and (
                "📋 Báo cáo hoàn chỉnh" in response_text
                or "# 9. Memo" in response_text
                or "### 9." in response_text
            ):
                save = Prompt.ask(
                    "\n[yellow]Lưu báo cáo vào file?[/yellow]",
                    choices=["y", "n"],
                    default="y",
                )
                if save == "y":
                    save_output(report_text, output_path)

    else:
        # skip_preview: Phase 3 output already streamed above
        report_text = response_text
        if output_path:
            save_output(report_text, output_path)


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Meeting Insight Agent — Powered by Claude"
    )
    parser.add_argument(
        "--transcript", "-t",
        help="Path to transcript text file",
        default=None,
    )
    parser.add_argument(
        "--output", "-o",
        help="Path to save the meeting report (.md)",
        default=None,
    )
    parser.add_argument(
        "--skip-preview",
        action="store_true",
        help="Skip Phase 2 preview, output report directly",
    )
    parser.add_argument(
        "--model", "-m",
        help=f"Claude model to use (default: {DEFAULT_MODEL})",
        default=DEFAULT_MODEL,
    )
    parser.add_argument(
        "--no-metadata",
        action="store_true",
        help="Skip metadata collection prompts",
    )
    args = parser.parse_args()

    # API key check
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        console.print(
            "[bold red]❌ ANTHROPIC_API_KEY chưa được set.[/bold red]\n"
            "Tạo file .env với nội dung: ANTHROPIC_API_KEY=sk-ant-..."
        )
        sys.exit(1)

    print_header()

    client = anthropic.Anthropic(api_key=api_key)
    system = load_system_prompt()

    # Collect inputs
    transcript = collect_transcript(args.transcript)
    if not transcript.strip():
        console.print("[red]Transcript trống — kết thúc.[/red]")
        sys.exit(1)

    metadata = "" if args.no_metadata else collect_metadata()

    console.print()
    console.print(Rule("[dim]Bắt đầu phân tích[/dim]"))

    run_agent(
        client=client,
        system=system,
        transcript=transcript,
        metadata=metadata,
        model=args.model,
        skip_preview=args.skip_preview,
        output_path=args.output,
    )


if __name__ == "__main__":
    main()
