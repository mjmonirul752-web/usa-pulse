"""Seed the database with 20 demo USA news articles. Safe to re-run."""
import sqlite3, os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "news.db")

A = [
 # (title, category, image_url, excerpt, body)
 ("Congress Reaches Bipartisan Deal on Federal Spending Bill",
  "politics", "https://picsum.photos/seed/uspol1/1200/700",
  "Lawmakers announced a last-minute agreement that keeps the government funded through the fall, averting a shutdown.",
  "Washington — Congressional leaders from both parties announced an agreement on a federal spending package, ending weeks of tense negotiation.\n\nThe deal funds the government through the end of the fiscal year and includes new resources for border security and disaster relief.\n\nThe bill now heads to the floor of both chambers, where it is expected to pass with bipartisan support.\n\nAnalysts say the compromise represents a rare moment of cooperation in a deeply divided Congress.\n\nIf signed into law, the measure would provide certainty for federal agencies and contractors through the next election cycle."),
 ("President Signs Executive Order on Domestic Manufacturing",
  "politics", "https://picsum.photos/seed/uspol2/1200/700",
  "A new executive order aims to boost American factories with tax incentives and workforce training programs.",
  "The White House unveiled a sweeping executive order designed to strengthen domestic manufacturing across key industries.\n\nThe order directs federal agencies to prioritize American-made goods in procurement and expands tax credits for manufacturers.\n\nOfficials estimate the policy could create tens of thousands of jobs over the next five years.\n\nBusiness groups welcomed the move, while some economists cautioned that implementation details will determine its real impact.\n\nThe administration says a follow-up legislative package will be sent to Congress next month."),
 ("Supreme Court Agrees to Hear Landmark Digital Privacy Case",
  "politics", "https://picsum.photos/seed/uspol3/1200/700",
  "Justices will decide whether law enforcement needs a warrant to access location data from smartphone apps.",
  "The Supreme Court added a major digital privacy case to its docket, setting the stage for a decision that could reshape how police use smartphone data.\n\nAt issue is whether investigators must obtain a warrant before accessing months of location history from commercial apps.\n\nCivil liberties groups filed briefs warning that unfettered access would create a surveillance dragnet.\n\nThe court is expected to hear arguments in the spring, with a ruling due by the end of its term.\n\nLegal scholars say the decision could rank among the most consequential privacy rulings of the decade."),
 ("Wall Street Rallies as Inflation Cools to Three-Year Low",
  "business", "https://picsum.photos/seed/usbiz1/1200/700",
  "Markets surged after new data showed consumer prices rising at their slowest pace since 2022.",
  "Stocks rallied broadly after the latest consumer price index report showed inflation easing to its lowest level in three years.\n\nThe S&P 500 climbed more than one percent, with rate-sensitive tech stocks leading gains.\n\nEconomists said the data strengthens the case for the Federal Reserve to begin easing interest rates.\n\nBond yields fell sharply as traders priced in a rate cut at the central bank's next meeting.\n\nStill, analysts warned that housing and service costs remain sticky, and the Fed has signaled it will move cautiously."),
 ("Major Airlines Announce Record Summer Travel Schedule",
  "business", "https://picsum.photos/seed/usbiz2/1200/700",
  "Carriers are adding thousands of new domestic routes to meet surging demand for summer vacations.",
  "The nation's largest airlines unveiled their biggest summer schedule in history, adding thousands of flights to popular destinations.\n\nThe expansion comes as bookings run well ahead of last year and airfares begin to moderate.\n\nIndustry executives said leisure demand remains exceptionally strong two years after the travel rebound began.\n\nAirports are also adding staff and new screening lanes to handle the expected record crowds.\n\nTravel experts advise passengers to book early, as fares for peak summer dates are expected to climb."),
 ("Small Business Optimism Hits Post-Pandemic High",
  "business", "https://picsum.photos/seed/usbiz3/1200/700",
  "A new survey shows entrepreneurs are the most confident they have been since 2019, led by easing costs.",
  "Small business optimism reached its highest level since before the pandemic, according to a new national survey.\nOwners cited easing input costs, stronger sales, and improved hiring conditions as key drivers.\n\nRestaurants and local retailers reported the biggest jump in confidence.\n\nStill, access to credit remains a top concern, with nearly a third of owners reporting difficulty obtaining loans.\n\nEconomists say the trend bodes well for job growth in the months ahead, as small firms account for a large share of new hiring."),
 ("AI Assistants Land on Millions of American Workstations",
  "tech", "https://picsum.photos/seed/ustech1/1200/700",
  "The country's biggest software makers shipped AI helpers to everyday office apps this week.",
  "Millions of American office workers woke up to new AI assistants baked directly into their email, spreadsheets, and documents.\n\nThe rollout marks the largest deployment of generative AI tools to date, spanning both consumer and enterprise subscriptions.\n\nEarly users report meaningful productivity gains, particularly for drafting emails and summarizing long documents.\n\nPrivacy researchers caution that enterprises should review data-retention settings before enabling the tools company-wide.\n\nAnalysts view the launch as the start of a broader shift in how everyday software gets built."),
 ("US Tech Giant Unveils Next-Gen Chip Made on American Soil",
  "tech", "https://picsum.photos/seed/ustech2/1200/700",
  "The company's most advanced processor yet rolls off a new fab in Arizona, a milestone for domestic chipmaking.",
  "A leading US technology company announced its most advanced processor to date — and, notably, one manufactured at its new Arizona facility.\n\nThe chip is the first flagship product of the domestic fab drive funded by recent federal incentives.\n\nExecutives called the moment a turning point for the American semiconductor supply chain.\n\nThe plant plans to ramp production through next year, with a second fab already under construction.\n\nSupply chain experts say the milestone reduces, though does not eliminate, reliance on overseas manufacturing."),
 ("FCC Moves to Expand Rural Broadband to 8 Million Homes",
  "tech", "https://picsum.photos/seed/ustech3/1200/700",
  "Regulators approved funding to connect underserved communities in nearly every state.",
  "Federal regulators approved a multi-billion dollar package to expand high-speed internet to roughly eight million rural homes.\n\nThe funding will flow through existing providers and new entrants, prioritizing areas with no broadband access today.\n\nRural advocates celebrated the decision, calling reliable internet a necessity for education, healthcare, and small business.\n\nConstruction is expected to begin within months, with the first connections coming online next year.\n\nOfficials say the program includes strict performance requirements to ensure funded networks deliver promised speeds."),
 ("Epic Comeback Sends Underdog Team to the Playoffs",
  "sports", "https://picsum.photos/seed/ussport1/1200/700",
  "Down by three with minutes to play, the home side staged one of the season's most dramatic finishes.",
  "In front of a roaring home crowd, the underdogs completed a stunning fourth-quarter comeback to clinch a playoff berth.\n\nTrailing by three scores with under six minutes to play, the team scored twice and forced a turnover to seal the win.\n\nThe victory capped a season in which the squad was written off by nearly every pundit in October.\n\nPlayers credited a mid-season coaching change and a locker room that never fractured.\n\nThe city announced a watch party downtown for next week's first-round game."),
 ("NBA Star Signs Record-Breaking Contract Extension",
  "sports", "https://picsum.photos/seed/ussport2/1200/700",
  "The deal keeps the franchise player in town and resets the market for superstar contracts.",
  "The franchise signed its cornerstone player to a record extension worth hundreds of millions over five years.\n\nThe agreement ends months of speculation about the star's future in free agency.\n\nTeam executives called the deal a statement that the club intends to contend for championships.\n\nThe contract resets the market for top-tier players and will shape negotiations league-wide this summer.\n\nFans celebrated the announcement at a hastily arranged arena event within hours of the news breaking."),
 ("US Women's National Team Advances to Tournament Final",
  "sports", "https://picsum.photos/seed/ussport3/1200/700",
  "A dominant second-half performance carried the team past a tough opponent and into Sunday's final.",
  "The US women's national team advanced to the tournament final with a commanding second-half performance.\n\nAfter a scoreless first half, the Americans broke through with two goals in ten minutes and never looked back.\n\nThe team has now won eleven straight matches under its new head coach.\n\nSunday's final against a familiar rival is expected to draw one of the biggest television audiences of the year.\n\nThe squad says it is focused on one thing: bringing home another trophy."),
 ("Hollywood Blockbuster Shatters Opening Weekend Records",
  "entertainment", "https://picsum.photos/seed/usent1/1200/700",
  "The summer tentpole earned more than any film in history over its first three days in US theaters.",
  "Hollywood has a new box office champion, as the season's most anticipated film shattered opening weekend records.\n\nThe movie grossed more than any release in history over its first three days in domestic theaters.\n\nStudios credited a massive marketing blitz, premium format screens, and a beloved franchise fanbase.\n\nTheater chains reported sold-out shows from coast to coast through the entire weekend.\n\nIndustry analysts now expect the film to rank among the highest-grossing releases ever by the end of its run."),
 ("Streaming Giant Greenlights Record Number of New Shows",
  "entertainment", "https://picsum.photos/seed/usent2/1200/700",
  "The platform announced its biggest original-content slate ever, with productions in 20 states.",
  "One of the country's biggest streaming platforms announced its largest slate of original programming ever.\n\nThe lineup includes dozens of new series and films, with productions planned across twenty states.\n\nThe investment is a boost for local film economies from Georgia to New Mexico.\n\nExecutives said the slate balances big-budget spectacles with lower-cost unscripted formats.\n\nThe announcement comes as competition among streamers for subscribers reaches its most intense phase yet."),
 ("Country Music's Biggest Night Delivers Surprises",
  "entertainment", "https://picsum.photos/seed/usent3/1200/700",
  "A tribute medley, a shock award upset, and a debut performance dominated the awards conversation.",
  "Country music's flagship awards show delivered a night full of surprises in Nashville.\n\nA newcomer beat out two legends for the night's top prize, prompting a standing ovation.\n\nThe show's tribute medley honoring a late icon brought the arena to tears.\n\nA surprise debut performance by a pop star gone country became the most talked-about moment online.\n\nOrganizers said the telecast drew its largest audience in five years."),
 ("Study: The Best US Cities for a Healthy Work-Life Balance",
  "lifestyle", "https://picsum.photos/seed/uslife1/1200/700",
  "Researchers ranked metro areas on commute time, green space, cost of living, and remote-work options.",
  "A new study ranked American cities on work-life balance, weighing commutes, green space, affordability, and remote-work availability.\n\nMid-size cities in the Midwest and Mountain West dominated the top of the list.\n\nResearchers found remote-friendly job markets strongly correlated with residents' reported wellbeing.\n\nHigh-cost coastal metros scored well on amenities but poorly on affordability and housing stress.\n\nThe authors hope the rankings help workers and employers make smarter location decisions."),
 ("National Parks Brace for Record Summer Crowds",
  "lifestyle", "https://picsum.photos/seed/uslife2/1200/700",
  "Park officials roll out timed entry and shuttle expansions as bookings surge past last year's peak.",
  "America's national parks are preparing for what officials expect to be the busiest summer on record.\n\nSeveral flagship parks will expand timed-entry reservation systems to protect trails and reduce congestion.\n\nShuttle services are being boosted, and visitors are urged to arrive before sunrise for the most popular sites.\n\nThe parks service is also hiring seasonal staff at elevated wages to fill positions faster.\n\nTravel writers say the trend reflects a lasting shift toward outdoor recreation since the pandemic."),
 ("The 30-Minute Weeknight Dinner Trend Taking Over American Kitchens",
  "lifestyle", "https://picsum.photos/seed/uslife3/1200/700",
  "Home cooks are ditching long recipes for fast, one-pan meals — and grocery aisles are adapting.",
  "A cooking trend focused on thirty-minute, one-pan weeknight dinners is reshaping how Americans shop and eat.\n\nSocial media recipe creators have driven billions of views for fast, minimal-ingredient meals.\n\nGrocery chains have responded with pre-cut vegetables, sauce bundles, and expanded ready-to-cook kits.\n\nNutritionists say the trend is a net positive if home cooks keep sodium and added fats in check.\n\nFood companies expect convenience formats to keep growing through the decade."),
 ("Record Heat Wave Challenges Power Grids Across the South",
  "world", "https://picsum.photos/seed/usworld1/1200/700",
  "Utilities ask customers to conserve as demand hits all-time highs in five states.",
  "An early-season heat wave brought record temperatures across the southern United States, straining power grids.\n\nUtilities in five states asked customers to reduce usage during peak evening hours as demand hit all-time highs.\n\nGrid operators said the system held, but reserve margins were thinner than at any point in recent years.\n\nCooling centers opened in major cities for residents without air conditioning.\n\nMeteorologists expect the pattern to persist for at least another week."),
 ("Allies Announce Joint Maritime Security Initiative",
  "world", "https://picsum.photos/seed/usworld2/1200/700",
  "The United States and partner nations unveiled a coordinated patrol plan for key shipping lanes.",
  "The United States and several partner nations announced a joint maritime security initiative covering key international shipping lanes.\n\nThe plan coordinates naval patrols, intelligence sharing, and escort operations for commercial vessels.\n\nOfficials described the effort as defensive, aimed at protecting freedom of navigation.\n\nShipping companies welcomed the announcement after a year of disruptive incidents on commercial routes.\n\nThe first coordinated patrols are expected to begin within weeks."),
]

def slugify(t):
    s = "".join(c if c.isalnum() else "-" for c in t.lower())
    while "--" in s: s = s.replace("--","-")
    return s.strip("-")[:80]

db = sqlite3.connect(DB_PATH)
db.execute("PRAGMA foreign_keys=ON")
for i, (title, cat, img, excerpt, body) in enumerate(A):
    slug = slugify(title)
    db.execute("""INSERT INTO articles
        (title, slug, category, image_url, excerpt, body, published_at, views)
        VALUES (?,?,?,?,?,?,?,?)""",
        (title, slug, cat, img, excerpt, body,
         f"December {25 - i}, 2026", 50 + i*13))
db.commit()
n = db.execute("SELECT COUNT(*) FROM articles").fetchone()[0]
print(f"Seeded. Total articles in DB: {n}")
db.close()
