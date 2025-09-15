import os
import sys
import json
import argparse
import logging
from typing import List, Dict, Any, Optional

try:
    from huggingface_hub import InferenceClient
except ImportError:
    print("❌ 'huggingface_hub' package is required. Please install: pip install --upgrade huggingface_hub", file=sys.stderr)
    sys.exit(1)

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(*args, **kwargs):
        return

try:
    from rich.console import Console
    from rich.logging import RichHandler
except ImportError:
    print("⚠️  For better output formatting install: pip install rich", file=sys.stderr)
    from logging import StreamHandler as RichHandler
    from types import SimpleNamespace
    Console = lambda: SimpleNamespace(print=print)

console = Console()

logging.basicConfig(
    level=logging.ERROR,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(rich_tracebacks=True)]
)

log = logging.getLogger("qwen-cli")


def try_load_env(path: Optional[str]) -> None:
    load_dotenv(dotenv_path=path if path else ".env")


def read_stdin_prompt() -> str:
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    return ""


def build_messages(user_text: str, system_text: Optional[str]) -> List[Dict[str, Any]]:
    messages: List[Dict[str, Any]] = []
    if system_text:
        messages.append({"role": "system", "content": system_text})
    messages.append({"role": "user", "content": user_text})
    return messages


def get_parser() -> argparse.ArgumentParser:
    epilog = """Example usage:
      qwen-cli -p "Tell me what you can do"
    """
    parser = argparse.ArgumentParser(
        description="🔮 Qwen-CLI — simple CLI tool to interact with Qwen 2.5 and other Hugging Face models.",
        epilog=epilog,
        formatter_class=argparse.RawTextHelpFormatter,
    )
    parser.add_argument("-m", "--model", default="Qwen/Qwen2.5-7B-Instruct",
                        help="Model name on Hugging Face (default: Qwen/Qwen2.5-7B-Instruct).")
    parser.add_argument("-p", "--prompt", help="Prompt text. If not provided, read from STDIN.")
    parser.add_argument("-s", "--system", help="Optional system instruction.")
    parser.add_argument("--endpoint", help="Custom Inference Endpoint URL.")
    parser.add_argument("--max-tokens", "-n", type=int, default=512, help="Max tokens (default: 512).")
    parser.add_argument("--temperature", "-t", type=float, default=0.7, help="Temperature (default: 0.7).")
    parser.add_argument("--top-p", type=float, default=0.95, help="Top-p (default: 0.95).")
    parser.add_argument("--stream", action="store_true", help="Stream output tokens.")
    parser.add_argument("--json", "-j", action="store_true", help="Print full JSON response.")
    parser.add_argument("--env-file", default=".env", help="Path to .env (default: ./.env).")
    return parser


def main():
    parser = get_parser()
    args = parser.parse_args()
    if len(sys.argv) == 1 and sys.stdin.isatty():
        parser.print_help(sys.stderr)
        sys.exit(0)
    try_load_env(args.env_file)

    api_key = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    if not api_key:
        console.print("⚠️  API token not found. Try:", style="yellow")
        console.print("   1. Run 'huggingface-cli login'")
        console.print("   2. Or add to .env: HUGGINGFACEHUB_API_TOKEN=...")
        sys.exit(1)

    user_text = args.prompt if args.prompt is not None else read_stdin_prompt()
    if not user_text:
        console.print("❌ No input text. Use --prompt or provide text via STDIN.", style="red")
        sys.exit(1)

    try:
        client = InferenceClient(
            base_url=args.endpoint if args.endpoint else None,
            model=None if args.endpoint else args.model,
            api_key=api_key
        )
    except Exception as e:
        log.error(f"Failed to initialize InferenceClient: {e}")
        sys.exit(2)

    messages = build_messages(user_text=user_text, system_text=args.system)

    try:
        if args.stream:
            stream = client.chat.completions.create(
                messages=messages,
                max_tokens=args.max_tokens,
                temperature=args.temperature,
                top_p=args.top_p,
                stream=True,
            )
            if args.json:
                chunks = [chunk.__dict__ for chunk in stream]
                console.print_json(json.dumps(chunks, ensure_ascii=False, indent=2))
            else:
                for chunk in stream:
                    for choice in getattr(chunk, "choices", []) or []:
                        delta = getattr(choice, "delta", None)
                        if delta and getattr(delta, "content", None):
                            print(delta.content, end="", flush=True)
                print()
        else:
            resp = client.chat.completions.create(
                messages=messages,
                max_tokens=args.max_tokens,
                temperature=args.temperature,
                top_p=args.top_p,
            )
            if args.json:
                console.print_json(json.dumps(resp.__dict__, ensure_ascii=False, indent=2))
            else:
                content = ""
                if resp and getattr(resp, "choices", None):
                    msg = getattr(resp.choices[0], "message", None)
                    if msg and getattr(msg, "content", None):
                        content = msg.content
                console.print(content)
    except Exception as e:
        log.error(f"Error during request: {e}")
        sys.exit(3)


if __name__ == "__main__":
    main()
