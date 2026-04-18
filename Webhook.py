#Imports
import difflib
import requests

#Varible
Countries = [
"Afghanistan",
"Albania",
"Algeria",
"Andorra",
"Angola",
"Antigua & Deps",
"Argentina",
"Armenia",
"Australia",
"Austria",
"Azerbaijan",
"Bahamas",
"Bahrain",
"Bangladesh",
"Barbados",
"Belarus",
"Belgium",
"Belize",
"Benin",
"Bhutan",
"Bolivia",
"Bosnia Herzegovina",
"Botswana",
"Brazil",
"Brunei",
"Bulgaria",
"Burkina",
"Burundi",
"Cambodia",
"Cameroon",
"Canada",
"Cape Verde",
"Central African Rep",
"Chad",
"Chile",
"China",
"Colombia",
"Comoros",
"Congo",
"Congo {Democratic Rep}",
"Costa Rica",
"Croatia",
"Cuba",
"Cyprus",
"Czech Republic",
"Denmark",
"Djibouti",
"Dominica",
"Dominican Republic",
"East Timor",
"Ecuador",
"Egypt",
"El Salvador",
"Equatorial Guinea",
"Eritrea",
"Estonia",
"Ethiopia",
"Fiji",
"Finland",
"France",
"Gabon",
"Gambia",
"Georgia",
"Germany",
"Ghana",
"Greece",
"Grenada",
"Guatemala",
"Guinea",
"Guinea-Bissau",
"Guyana",
"Haiti",
"Honduras",
"Hungary",
"Iceland",
"India",
"Indonesia",
"Iran",
"Iraq",
"Ireland",
"Israel",
"Italy",
"Ivory Coast",
"Jamaica",
"Japan",
"Jordan",
"Kazakhstan",
"Kenya",
"Kiribati",
"Korea North",
"Korea South",
"Kosovo",
"Kuwait",
"Kyrgyzstan",
"Laos",
"Latvia",
"Lebanon",
"Lesotho",
"Liberia",
"Libya",
"Liechtenstein",
"Lithuania",
"Luxembourg",
"Macedonia",
"Madagascar",
"Malawi",
"Malaysia",
"Maldives",
"Mali",
"Malta",
"Marshall Islands",
"Mauritania",
"Mauritius",
"Mexico",
"Micronesia",
"Moldova",
"Monaco",
"Mongolia",
"Montenegro",
"Morocco",
"Mozambique",
"Myanmar",
"Namibia",
"Nauru",
"Nepal",
"Netherlands",
"New Zealand",
"Nicaragua",
"Niger",
"Nigeria",
"Norway",
"Oman",
"Pakistan",
"Palau",
"Panama",
"Papua New Guinea",
"Paraguay",
"Peru",
"Philippines",
"Poland",
"Portugal",
"Qatar",
"Romania",
"Russian Federation",
"Rwanda",
"St Kitts & Nevis",
"St Lucia",
"Saint Vincent & the Grenadines",
"Samoa",
"San Marino",
"Sao Tome & Principe",
"Saudi Arabia",
"Senegal",
"Serbia",
"Seychelles",
"Sierra Leone",
"Singapore",
"Slovakia",
"Slovenia",
"Solomon Islands",
"Somalia",
"South Africa",
"South Sudan",
"Spain",
"Sri Lanka",
"Sudan",
"Suriname",
"Swaziland",
"Sweden",
"Switzerland",
"Syria",
"Taiwan",
"Tajikistan",
"Tanzania",
"Thailand",
"Togo",
"Tonga",
"Trinidad & Tobago",
"Tunisia",
"Turkey",
"Turkmenistan",
"Tuvalu",
"Uganda",
"Ukraine",
"United Arab Emirates",
"United Kingdom",
"United States",
"Uruguay",
"Uzbekistan",
"Vanuatu",
"Vatican City",
"Venezuela",
"Vietnam",
"Yemen",
"Zambia",
"Zimbabwe"
]
Webhook = "https://discord.com/api/webhooks/1494502937492197478/L9duqAYQLz9mLTbZjY3xlKz0t0n_x1qjuaVx7hP9tfMZWLqoZkiLdrKqq2BtFCTbza6p"
Use_Default_Webhook = False

#Intro
print("\n\nHello! I am M.E.L.V.I.N.E (The E is silent)\nthis will be a simple webhook text message sender for discord!\nYou will find your responses online.\n")

#Name
Name = input("What may I call you?: ").strip()

#Age
Age = input("How old are you?: ")
while True:
    if Age.isdigit() and 0 < int(Age) < 120:
        break
    else:
        Age = input("Please enter a valid age: ")

#Country
while True:
    Country = input("What country are you from?: ").strip()
    CloseMatch = difflib.get_close_matches(Country, Countries, n = 1, cutoff = 0.6)
    
    if CloseMatch:
        Country = CloseMatch[0]
        break
    else:
        print("Please enter a valid country: ")

#Webhook
Answer = input("Do you want to use my default webhook? (Yes/No): ").strip().lower()

while True:
    
    if Answer in ["yes", "y"]:
        Use_Default_Webhook = True
        break
    elif Answer in ["no", "n"]: 
        Use_Default_Webhook = False
        break
    else:
        Answer= input("Not a valid answer, please answer with Yes or No:").strip().lower()
    


        
if Use_Default_Webhook == True:
    pass
else:
    print("Now, please enter your webhook URL: ")
    Webhook = input("Webhook URL: ")

    while True:
        if Webhook.startswith("https://discord.com/api/webhooks/"):
            break
        else:
            Webhook = input("Please enter a valid webhook URL: ")
            

data = {
    "embeds": [
        {
            "title": "WebhookExperimental - User Information",
            "color": 15548997,
            "fields": [
                {"name": "Name", "value": Name, "inline": True},
                {"name": "Age", "value": Age, "inline": True},  
                {"name": "Country", "value": Country, "inline": True}
            ]
        }
    ],
}

response = requests.post(Webhook, json = data)
if response.status_code == 204:
    print("Message sent successfully!\n")
else:
    print(response.status_code)
    print(response.text)