import requests
from lxml import html
import re
import sys
import pprint
from profilepic import pp_download  # Ensure this module exists and is correctly implemented

def display_banner():
    print('\t""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""')
    print('\t                       Instagram Profile Data Grabber                     ')
    print('\t""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""')

def fetch_profile_data(username):
    display_banner()
    '''Fetches Instagram profile details for a given username.
    Returns a dictionary containing profile information.
    '''
    url = f"https://www.instagram.com/{username}/?hl=en"
    response = requests.get(url)
    tree = html.fromstring(response.content)
    meta_description = tree.xpath('//meta[starts-with(@name,"description")]/@content')

    if meta_description:
        meta_description = meta_description[0].split(', ')
        followers = meta_description[0][:-9].strip()
        following = meta_description[1][:-9].strip()
        posts = re.findall(r'\d+[,]*', meta_description[2])[0]
        name = re.findall(r'name":"([^"]+)"', response.text)[0]
        about_info = re.findall(r'"description":"([^"]+)"', response.text)[0]

        profile_data = {
            'success': True,
            'profile': {
                'name': name,
                'profile_url': url,
                'username': username,
                'followers': followers,
                'following': following,
                'posts': posts,
                'about_info': about_info
            }
        }
    else:
        profile_data = {
            'success': False,
            'profile': {}
        }
    return profile_data

# Main execution
if __name__ == "__main__":
    if len(sys.argv) == 2:
        user_name = sys.argv[1]
        profile_info = fetch_profile_data('krishnavamsi_b')
        pp_download(user_name)  # Ensure this function is correctly defined in profilepic
        pprint.pprint(profile_info)
    else:
        print('Invalid parameters. Valid command:\n\tUsage: python main.py username')
