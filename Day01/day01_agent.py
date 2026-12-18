"""Local, keyword-based simulation using fictional EBS volumes."""


def get_volumes():
    return [
        {"id": "vol-001", "encrypted": True, "size": 100},
        {"id": "vol-002", "encrypted": False, "size": 200},
        {"id": "vol-003", "encrypted": False, "size": 500},
        {"id": "vol-004", "encrypted": True, "size": 150},
    ]


def find_unencrypted_volumes(inventory):
    return [volume for volume in inventory if not volume["encrypted"]]


def generate_report(findings):
    print("AWS SECURITY REPORT")
    print(f"Unencrypted volumes: {len(findings)}")
    for volume in findings:
        print(f"{volume['id']} | {volume['size']} GiB")
    total = sum(volume["size"] for volume in findings)
    print(f"Total affected storage: {total} GiB")


def run_agent(request):
    if "unencrypted" in request.lower():
        generate_report(find_unencrypted_volumes(get_volumes()))
    else:
        print("Unsupported request")


if __name__ == "__main__":
    run_agent(input("Ask your AWS agent: "))
