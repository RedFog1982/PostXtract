import argparse
from pathlib import Path

from postxtract.extractors.x import XExtractor
from postxtract.renderers.html import render_post_to_html
from postxtract.renderers.json import render_post_to_json
from postxtract.router import detect_platform


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="postxtract",
        description="Extract and archive posts from supported social platforms.",
    )

    parser.add_argument(
        "url",
        nargs="?",
        help="The post URL to extract.",
    )

    output_group = parser.add_mutually_exclusive_group()
    output_group.add_argument(
        "--json",
        action="store_true",
        help="Render extracted post data as JSON.",
    )
    output_group.add_argument(
        "--html",
        action="store_true",
        help="Render extracted post data as HTML.",
    )

    parser.add_argument(
        "--output",
        type=str,
        help="Write the rendered output to a file.",
    )

    args = parser.parse_args(argv)

    if not args.url:
        parser.print_help()
        return

    platform = detect_platform(args.url)

    if platform == "x":
        extractor = XExtractor()
        post = extractor.extract(args.url)

        if args.html:
            rendered_output = render_post_to_html(post)
        elif args.json:
            rendered_output = render_post_to_json(post)
        else:
            rendered_output = str(post)

        if args.output:
            output_path = Path(args.output)
            output_path.write_text(rendered_output, encoding="utf-8")
            print(f"Saved output to: {output_path}")
            return

        print(rendered_output)
        return

    print(f"Detected platform: {platform}")
    print("Extractor not implemented yet.")