from storage import  add_entry,search_entry,load_entry,delete_line


def main() -> None:

    # test add_entry
    result = add_entry("hello", "it works fine")
    assert result["text"] == "hello"
    assert result["tag"] == "it works fine"
    #
    result2 = add_entry(1, 3)
    assert result2["text"] == 1
    assert result2["tag"] == 3

    result3 = add_entry("__", "__")
    assert result3["text"] == "__"
    assert result3["tag"] == "__"
    print("adding test passed")

    # test search_entry
    load_entry()

    search0 = search_entry("hello")
    for i in search0:
        assert i["text"] == "hello"
    print("search test passed")

    # tesst delete_entry
    deleted = []
    deleted.append(delete_line("hello"))
    deleted.append(delete_line(1))
    deleted.append(delete_line("__"))

    print("deleting the following lines")
    for d in deleted:
        print(d)
    print("deleted test is passed")

if __name__ == "__main__":
    main()
