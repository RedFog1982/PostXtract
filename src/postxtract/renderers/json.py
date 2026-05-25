import json
from dataclasses import asdict

from postxtract.models import PostData


def render_post_to_json(post: PostData) -> str:
    return json.dumps(asdict(post), indent=2, ensure_ascii=False)