from todo.cli import build_parser

def test_cli_add_parsing():
    parser = build_parser()
    args = parser.parse_args(["add", "Buy milk"])

    assert args.command == "add"
    assert args.title == "Buy milk"


def test_cli_done_parsing():
    parser = build_parser()
    args = parser.parse_args(["done", "123"])

    assert args.command == "done"
    assert args.id == "123"
