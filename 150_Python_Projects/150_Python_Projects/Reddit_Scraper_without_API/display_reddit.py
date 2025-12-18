import sqlite3
import os


def establish_connection():
    """
    Establishes a connection to the SQLite database file.
    :return: SQLite connection object
    """
    db_path = os.path.abspath('SubredditDatabase.db')
    connection = sqlite3.connect(db_path)
    return connection


def fetch_posts(connection):
    """
    Fetches all posts from the database and filters by the given subreddit.
    :param connection: SQLite connection object
    """
    subreddit_to_search = input("\nEnter subreddit to search (format: r/): ")
    post_count = 0

    cursor = connection.cursor()
    cursor.execute('SELECT * FROM posts')  # SQL query to fetch all posts
    posts = cursor.fetchall()

    for post in posts:
        if subreddit_to_search in post:
            post_count += 1
            print(f'\nTAG: {post[1]}\nPOST TITLE: {post[2]}\nAUTHOR: {post[3]}\n'
                  f'TIME STAMP: {post[4]}\nUPVOTES: {post[5]}\nCOMMENTS: {post[6]}\n'
                  f'URL: {post[7]}\n')

    if post_count:
        print(f'{post_count} posts fetched from database\n')
    else:
        print('\nNo posts found for this subreddit\n')


def main():
    """
    Main function to run the database search and user interface loop.
    """
    connection = establish_connection()

    while True:
        fetch_posts(connection)

        user_input = input('\nPress (y) to search again or any other key to exit: ').lower()
        if user_input != 'y':
            print('\nExiting..\n')
            break

    connection.close()


if __name__ == "__main__":
    main()
