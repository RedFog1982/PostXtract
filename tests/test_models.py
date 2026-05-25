import json

from postxtract.cli import main


def test_cli_outputs_json_for_x_url(capsys):
    main(["https://x.com/user/status/123", "--json"])

    captured = capsys.readouterr()
    data = json.loads(captured.out)

    assert data["platform"] == "x"
    assert data["original_url"] == "https://x.com/user/status/123"
    assert data["post_id"] == "123"
    assert data["author_handle"] == "user"
    assert data["post_text"] == "Placeholder extracted text from X post."
    assert data["media"] == []