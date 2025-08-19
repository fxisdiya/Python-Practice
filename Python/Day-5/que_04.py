#  Create a python module named "mapquest" for abstracting the interactions with Mapquest API.
#   	Implement a demo function which will utilize the functionality.
#   	Using separate module instead of direct requests will avoid duplicate code for handling exceptions,
#   	retry-mechanism, authentication, etc.
#   	And it will be easy to update code in future at only one place instead of in each file it is used.
# GeoCoding API: https://developer.mapquest.com/documentation/geocoding-api/
# Getting Auth Key: https://developer.mapquest.com/user/me/apps
# Only following geocoding related endpoints needs to be integrated (GET and POST).
# - geocoding/v1/address
# - geocoding/v1/reverse
# - geocoding/v1/batch
# - Use request.Session(...) to avoid repetition of authentication or header setting etc.
# - Do appropriate logging in log file
# - Use retry mechanism
# - Use exception handling
# Usage:
# - import mapquest
# - client = mapquest.MapQuest(...)
# - response = client.get_address(...)
# - response = client.post_address(...)
# - response = client.get_reverse(...)

import mapquest

client = mapquest.MapQuest("YOUR_AUTH_KEY")

response = client.get_address("1600 Amphitheatre Parkway, Mountain View, CA")
