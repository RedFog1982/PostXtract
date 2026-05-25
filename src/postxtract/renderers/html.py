from html import escape

from postxtract.models import PostData


def render_post_to_html(post: PostData) -> str:
    author_name = escape(post.author_display_name or "")
    author_handle = escape(post.author_handle or "")
    post_text = escape(post.post_text or "")
    original_url = escape(post.original_url or "")
    created_at = escape(post.created_at or "")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>PostXtract</title>
  <style>
    body {{
      font-family: Arial, sans-serif;
      background: #f5f5f5;
      margin: 0;
      padding: 2rem;
    }}

    .post-card {{
      max-width: 700px;
      margin: 0 auto;
      background: white;
      border: 1px solid #ddd;
      border-radius: 16px;
      padding: 1.5rem;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
    }}

    .post-header {{
      margin-bottom: 1rem;
    }}

    .author-name {{
      font-weight: bold;
      font-size: 1.1rem;
    }}

    .author-handle {{
      color: #666;
      margin-top: 0.25rem;
    }}

    .post-text {{
      white-space: pre-wrap;
      line-height: 1.5;
      margin: 1rem 0;
    }}

    .post-meta {{
      color: #777;
      font-size: 0.9rem;
      margin-top: 1rem;
    }}

    .post-link {{
      margin-top: 1rem;
      display: inline-block;
    }}
  </style>
</head>
<body>
  <article class="post-card">
    <header class="post-header">
      <div class="author-name">{author_name}</div>
      <div class="author-handle">@{author_handle}</div>
    </header>

    <section class="post-text">{post_text}</section>

    <footer class="post-meta">
      <div>Platform: {escape(post.platform)}</div>
      <div>Post ID: {escape(post.post_id or "")}</div>
      <div>Created at: {created_at}</div>
      <a class="post-link" href="{original_url}">Original post</a>
    </footer>
  </article>
</body>
</html>
"""