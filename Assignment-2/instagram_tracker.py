views = int(input("Enter total views: "))
likes = int(input("Enter total likes: "))
comments = int(input("Enter total comments: "))

engagement_rate = ((likes + comments) / views) * 100

print("Total Views:", views)
print("Total Likes:", likes)
print("Total Comments:", comments)
print("Engagement Rate:", engagement_rate, "%")