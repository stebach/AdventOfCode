"""
Module for running through the local folders, run solutions that haven't been run yet,
and force run the solution for the current day
"""

import argparse
import os
import subprocess
import re
import sys
import time
from datetime import date, datetime
import requests

def load_ca_bundle():
    """CA bundle path in case the system has something like Zscaler in place..."""
    config_file = "./ca_bundle.txt"
    if os.path.exists(config_file):
        with open(config_file, "r", encoding="utf-8") as f:
            path = f.readline().strip()
        if path:
            return path
    return True

CA_BUNDLE = load_ca_bundle()

def run_scripts():
    """run through the folders, check run scripts that haven't been run yet."""
    for year in os.listdir("./years/"):
        if re.match(r'^20[0-9]{2}$', year):
            for file in os.listdir("./years/" + year):
                if re.match(r'^day[0-9]{2}\.py$', file):
                    run_script(year, file[3:5])
    today = str(date.today())
    if today[5:7] == "12" and int(today[8:10]) < 26 and datetime.now().hour > 5:
        run_script(day=today[8:10], year=today[0:4], force=True)

def fetch_input(year, day):
    """Download input.txt for a certain year / day from adventofcode.com, if it is missing."""
    path = "./years/" + year + "/day" + day
    input_file = path + "/input.txt"
    if os.path.exists(input_file):
        return False

    print ("\nFetching input for " + year + "/" + day + "\n")
    file_url = "https://adventofcode.com/" + year + "/day/" + day.lstrip("0") + "/input"

    cookie_file = "./session.txt"
    if not os.path.exists(cookie_file):
        print("no session file found!")
        sys.exit()
    # Cookie for authentication
    with open(cookie_file, "r", encoding="utf-8") as f:
        cookies = {
            'session': f.readline().strip()
        }

    os.makedirs(path, exist_ok=True)
    response = requests.get(file_url, cookies=cookies, timeout=10, verify=CA_BUNDLE)
    if response.status_code == 200:
        # Write the content of the response to a file
        with open(input_file, 'wb') as file:
            file.write(response.content.rstrip())
    else:
        print(f"Failed to download the file. Status code: {response.status_code}")
    return True

def fetch_inputs(targets):
    """
    Only download missing inputs, without running anything.
    Targets are years (YYYY, all day folders of that year) or single days (YYYY/DD).
    """
    days = []
    for target in targets:
        if re.match(r'^20[0-9]{2}$', target):
            year_path = "./years/" + target
            if os.path.isdir(year_path):
                days += [(target, d[3:5]) for d in sorted(os.listdir(year_path))
                         if re.match(r'^day[0-9]{2}$', d)]
        elif re.match(r'^20[0-9]{2}/[0-9]{2}$', target):
            days.append((target[0:4], target[5:7]))
        else:
            print("wrong format: " + target + " - use YYYY or YYYY/DD")
            sys.exit(1)

    downloaded = False
    for year, day in days:
        if downloaded:
            time.sleep(1)  # be nice to the AoC servers
        downloaded = fetch_input(year, day)

def run_script(year, day, force=False):
    """
    run a single script for a certain year / day
    if "force" is set to True and the script does not exists, it will be created from template.txt
    and the input will be imported from adventofcode.com
    """

    result_file = "./years/" +  year + "/day" + day + "/output.txt"
    if not os.path.exists(result_file) or force:
        print ("\nRunning day " + day + " of year " + year + "\n")

    path = "./years/" + year
    if force and not os.path.exists(path):
        os.mkdir(path)

    path = path + '/day' + day
    if force and not os.path.exists(path):
        os.mkdir(path)

    python_file = path + "/solve_" + year + "_" + day + ".py"
    if force and not os.path.exists(python_file):
        print ("Creating default script\n")

        with open("./template.txt", "r", encoding="utf-8") as template_file:
            data = template_file.read()
            template_file.close()
            with open(python_file, "w", encoding="utf-8") as file:
                file.write(data.replace("{{day}}", day).replace("{{year}}", year))
                file.close()

    test_file = path + "/test_" + year + "_" + day + ".py"
    if force and not os.path.exists(test_file):
        print ("Creating test file\n")

        with open("./testtemplate.txt", "r", encoding="utf-8") as template_file:
            data = template_file.read()
            template_file.close()
            with open(test_file, "w", encoding="utf-8") as file:
                file.write(data.replace("{{day}}", day).replace("{{year}}", year))
                file.close()

    fetch_input(year, day)

    if not os.path.exists(result_file) or force:
        output = subprocess.check_output(["python3", python_file], text=True)

        f = open(result_file, "w", encoding="utf-8")
        f.write(output)
        f.close()

        print("\n")

parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")
parser.add_argument("--input", nargs="+", metavar="YYYY[/DD]",
                    help="only download missing input.txt files for these years / days")
args = parser.parse_args()

if args.input:
    fetch_inputs(args.input)
    sys.exit()

run_scripts()
if os.path.exists('./force.txt'):
    with open("./force.txt", "r", encoding="utf-8") as force_file:
        data = force_file.read().strip().split(',')
        if len(data) == 2 and len(data[0]) == 4 and len(data[1]) == 2:
            run_script(day=data[1], year=data[0], force=True)
        else:
            print("wrong format in force file - use YYYY,DD")