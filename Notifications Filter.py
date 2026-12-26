#Notifications Filter
blocked = ["Games", "Ads", "Spam"]
notifications = ["Messages", "Ads", "Instagram", "Games", "Email", "Spam"]
allowed_list = []
blocked_list = []
for app in notifications:
    if app in blocked:
        blocked_list.append(app)
    else:
        allowed_list.append(app)
print("Allowed:", allowed_list)
print("Blocked:", blocked_list)