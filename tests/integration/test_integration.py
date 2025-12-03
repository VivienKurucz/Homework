def test_length():
    with open('hw.txt', 'r') as f:
        content = f.read()
    assert len(content) > 8
