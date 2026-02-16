#taking command line argguments
#fething data from github issues api

import argparse 
import requests
import json


#this function is basically for taking input 
def argement_parser():


    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required = True)
    parser.add_argument("--limit", type = int, default = 1)
    parser.add_argument("--state", choices = ["open", "closed", "all"], default = "open")
    parser.add_argument("--out", default = None)
    args = parser.parse_args()

    print(f"repo is: {args.repo}")
    return args



def response_git(args):
    repo_name  = args.repo
    limit = args.limit
    state  = args.state
    output_format = args.out 

    url = f"https://api.github.com/repos/{repo_name}/issues?state={state}" #this is an api endpoint (a data address)

    print(f"the api url is : {url}")



    response = requests.get(url) # this is a http request

    print(f"status: {response.status_code}")

    if response.status_code  == 200:
        data = response.json() 
        filtered_data = data[:limit]
        print("data fetched successfully")


        print(f"\n The First {limit} Issues\n")

        for issue in filtered_data:
           number  = issue["number"]
           title = issue["title"]
           state = issue["state"]
           username = issue["user"]["login"]
           print(f"#{number} [{state}] by {username}")
           print(f"title: {title}")
           print("-" * 50)
        return filtered_data

    else:
        print(response.status_code)
        print("failed to fetch data")

    

def print_output(filtered_data, output_format):


    cleaned_data = []
    for item in filtered_data:
        cleaned_item  = {

            "number": item["number"],
            "title": item["title"],
            "state": item["state"],
            "username": item["user"]["login"]

        }
        cleaned_data.append(cleaned_item)

    
    if output_format != None:
        with open(output_format, "w") as file:
            json.dump(cleaned_data, file , indent = 4)
        print(f"data saved to {output_format}")
    else: 
        print("output format not supported. P.S IF YOU WANT TO PRINT TO TERMINAL JUST DONT SPECIFY THE --out ARGUMENT")
    








if __name__ == "__main__":
    args = argement_parser()
    data = response_git(args)
    print_output(data, args.out)