import instaloader

# Create an instance of Instaloader class
instagram_loader = instaloader.Instaloader()

# Load a profile from an Instagram handle
target_profile = instaloader.Profile.from_username(instagram_loader.context, input("Enter the Insta username:"))

print(type(target_profile))

print("Username: ", target_profile.username)
print("User ID: ", target_profile.userid)
print("Number of Posts: ", target_profile.mediacount)
print("Followers: ", target_profile.followers)
print("Followees: ", target_profile.followees)
print("Bio: ", target_profile.biography, target_profile.external_url)

