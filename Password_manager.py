import argparse
import json
import os
import random
import string

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

parser = argparse.ArgumentParser()

parser.add_argument("command", choices=["add", "list", "get","delete","generate"])
parser.add_argument("--site")
parser.add_argument("--username")
parser.add_argument("--password")

args = parser.parse_args()

data = load_data()

if args.command == "add":
    data[args.site] = {
        "username": args.username,
        "password": args.password
    }
    save_data(data)
    print("Credential Added Successfully!")

elif args.command == "list":
    for site in data:
        print(site)
elif args.command == "get":
    if args.site in data:
        print("Username:", data[args.site]["username"])
        print("Password:", data[args.site]["password"])
    else:
        print("Site not found!")
elif args.command == "delete":
    print("DELETE COMMAND RUNNING")
    if args.site in data:
        del data[args.site]
        save_data(data)
        print("Credential Deleted Successfully!")
    else:
        print("Site not found!")
elif args.command == "generate":
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(characters) for _ in range(12))
    print("Generated Password:", password)
    