from datetime import date

from django.core.management.base import BaseCommand

from games.models import Game, Genre


STEAM_GAMES = [
    {
        "title": "Dota 2",
        "steam_url": "https://store.steampowered.com/app/570/",
        "developer": "Valve",
        "publisher": "Valve",
        "release_date": date(2013, 7, 9),
        "description": (
            "An ever-evolving multiplayer arena where more than a hundred heroes "
            "bring different abilities and strategies to every match. Team up, "
            "build your approach, and battle for control of the map."
        ),
        "genres": ["Action", "Strategy", "MOBA"],
    },
    {
        "title": "PUBG: BATTLEGROUNDS",
        "steam_url": "https://store.steampowered.com/app/578080/",
        "trailer_url": "https://www.youtube.com/watch?v=W7AEuBop_IU",
        "developer": "PUBG Corporation",
        "publisher": "KRAFTON, Inc.",
        "release_date": date(2017, 12, 21),
        "description": (
            "Drop into a large survival arena, search for equipment, and outlast "
            "the other squads as the playable area closes in. Play solo or team up."
        ),
        "genres": ["Action", "Shooter", "Battle Royale"],
    },
    {
        "title": "Team Fortress 2",
        "steam_url": "https://store.steampowered.com/app/440/",
        "developer": "Valve",
        "publisher": "Valve",
        "release_date": date(2007, 10, 10),
        "description": (
            "A team-based shooter built around distinct character classes, each "
            "with its own tools and role. Choose a class, work with your team, "
            "and jump into objective-focused matches."
        ),
        "genres": ["Action", "Shooter", "Team-Based"],
    },
    {
        "title": "Apex Legends",
        "steam_url": "https://store.steampowered.com/app/1172470/",
        "developer": "Respawn",
        "publisher": "Electronic Arts",
        "release_date": date(2020, 11, 4),
        "description": (
            "A squad-based hero shooter set in the Apex Games. Pick a Legend, "
            "combine abilities with your squad, and compete to be the last team standing."
        ),
        "genres": ["Action", "Shooter", "Battle Royale", "Hero Shooter"],
    },
    {
        "title": "Warframe",
        "steam_url": "https://store.steampowered.com/app/230410/",
        "developer": "Digital Extremes",
        "publisher": "Digital Extremes",
        "release_date": date(2013, 3, 25),
        "description": (
            "Play as a Tenno warrior in a cooperative science-fiction action game. "
            "Customize Warframes and weapons, then take on missions across the Origin System."
        ),
        "genres": ["Action", "Shooter", "RPG", "Co-op"],
    },
    {
        "title": "Marvel Rivals",
        "steam_url": "https://store.steampowered.com/app/2767030/Marvel_Rivals/",
        "developer": "NetEase Games",
        "publisher": "NetEase Games",
        "release_date": date(2024, 12, 5),
        "description": (
            "A team-based superhero PvP shooter featuring Marvel characters, "
            "team-up abilities, and destructible battle arenas."
        ),
        "genres": ["Action", "Shooter", "Hero Shooter", "Team-Based"],
    },
    {
        "title": "War Thunder",
        "steam_url": "https://store.steampowered.com/app/236390/",
        "developer": "Gaijin Entertainment",
        "publisher": "Gaijin Network Ltd",
        "release_date": date(2013, 8, 15),
        "description": (
            "A large-scale online military action game featuring aircraft, armored "
            "vehicles, and naval forces from different eras. Build a lineup and "
            "take part in combined-arms battles."
        ),
        "genres": ["Action", "Simulation", "Military"],
    },
    {
        "title": "Stardew Valley",
        "steam_url": "https://store.steampowered.com/app/413150/",
        "developer": "ConcernedApe",
        "publisher": "ConcernedApe",
        "release_date": date(2016, 2, 26),
        "description": (
            "Leave the city behind and start a new life in the valley. Build a farm, "
            "meet the locals, explore caves, and shape your days at your own pace."
        ),
        "price": "419.95",
        "genres": ["Indie", "RPG", "Simulation"],
    },
    {
        "title": "Terraria",
        "steam_url": "https://store.steampowered.com/app/105600/",
        "developer": "Re-Logic",
        "publisher": "Re-Logic",
        "release_date": date(2011, 5, 16),
        "description": (
            "Dig, fight, explore, and build in a world shaped by you. Search for "
            "resources, craft new gear, take on challenging enemies, and create a home."
        ),
        "price": "335.00",
        "genres": ["Action", "Adventure", "Indie", "RPG"],
    },
    {
        "title": "ELDEN RING",
        "steam_url": "https://store.steampowered.com/app/1245620/ELDEN_RING/",
        "developer": "FromSoftware, Inc.",
        "publisher": "FromSoftware, Inc., Bandai Namco Entertainment",
        "release_date": date(2022, 2, 24),
        "description": (
            "Explore the Lands Between in a dark fantasy action RPG. Discover a vast "
            "world, uncover its history, and face formidable enemies on the path to "
            "becoming Elden Lord."
        ),
        "price": "2399.00",
        "genres": ["Action", "RPG", "Open World"],
    },
    {
        "title": "Cyberpunk 2077",
        "steam_url": "https://store.steampowered.com/app/1091500/Cyberpunk_2077/",
        "developer": "CD PROJEKT RED",
        "publisher": "CD PROJEKT RED",
        "release_date": date(2020, 12, 10),
        "description": (
            "Play as V, a mercenary navigating the streets and power struggles of "
            "Night City. Customize your character and choose how to approach each job."
        ),
        "price": "2599.00",
        "genres": ["Action", "RPG", "Open World"],
    },
    {
        "title": "Baldur's Gate 3",
        "steam_url": "https://store.steampowered.com/app/1086940/Baldurs_Gate_3/",
        "developer": "Larian Studios",
        "publisher": "Larian Studios",
        "release_date": date(2023, 8, 3),
        "description": (
            "Gather a party and shape an adventure in the Forgotten Realms. Make "
            "choices that change the story and take on turn-based battles in this "
            "fantasy role-playing game."
        ),
        "price": "2599.00",
        "genres": ["Adventure", "RPG", "Strategy"],
    },
    {
        "title": "Brawlhalla",
        "steam_url": "https://store.steampowered.com/app/291550/",
        "developer": "Blue Mammoth Games",
        "publisher": "Ubisoft",
        "release_date": date(2017, 10, 17),
        "description": "A colorful platform fighter with online and local matches, ranked play, and a large roster of Legends.",
        "genres": ["Action", "Fighting", "Platformer"],
    },
    {
        "title": "Destiny 2",
        "steam_url": "https://store.steampowered.com/app/1085660/",
        "developer": "Bungie",
        "publisher": "Bungie",
        "release_date": date(2019, 10, 1),
        "description": "Explore a science-fiction universe through missions, cooperative activities, and competitive matches as a Guardian.",
        "genres": ["Action", "Shooter", "RPG", "Co-op"],
    },
    {
        "title": "The Sims 4",
        "steam_url": "https://store.steampowered.com/app/1222670/",
        "developer": "Maxis",
        "publisher": "Electronic Arts",
        "release_date": date(2014, 9, 2),
        "description": "Create Sims, design homes, and guide characters through everyday stories in a life simulation game.",
        "genres": ["Simulation", "Casual", "Building"],
    },
    {
        "title": "Unturned",
        "steam_url": "https://store.steampowered.com/app/304930/",
        "developer": "Smartly Dressed Games",
        "publisher": "Smartly Dressed Games",
        "release_date": date(2017, 7, 7),
        "description": "Explore a blocky open world, gather supplies, build a base, and play solo or with others in a survival sandbox.",
        "genres": ["Action", "Adventure", "Survival", "Sandbox"],
    },
    {
        "title": "Yu-Gi-Oh! Master Duel",
        "steam_url": "https://store.steampowered.com/app/1449850/",
        "developer": "KONAMI",
        "publisher": "KONAMI",
        "release_date": date(2022, 1, 18),
        "description": "Build a deck and play the Yu-Gi-Oh! Trading Card Game in online duels and solo scenarios.",
        "genres": ["Strategy", "Card Game", "Free to Play"],
    },
    {
        "title": "World of Warships",
        "steam_url": "https://store.steampowered.com/app/552990/",
        "developer": "Wargaming Group Limited",
        "publisher": "Wargaming Group Limited",
        "release_date": date(2017, 11, 15),
        "description": "Collect and customize naval ships, then join online team battles across historic sea maps.",
        "genres": ["Action", "Simulation", "Strategy"],
    },
    {
        "title": "Goose Goose Duck",
        "steam_url": "https://store.steampowered.com/app/1568590/",
        "developer": "Gaggle Studios, Inc.",
        "publisher": "Gaggle Studios, Inc.",
        "release_date": date(2021, 10, 3),
        "description": "A social deduction party game where groups complete objectives while trying to figure out who is working against them.",
        "genres": ["Casual", "Strategy", "Party Game"],
    },
    {
        "title": "Super Animal Royale",
        "steam_url": "https://store.steampowered.com/app/843380/",
        "developer": "Pixile",
        "publisher": "Pixile",
        "release_date": date(2021, 8, 26),
        "description": "A bright, top-down multiplayer battle royale with animal characters, team modes, and a social island to explore.",
        "genres": ["Action", "Indie", "Battle Royale"],
    },
    {
        "title": "eFootball",
        "steam_url": "https://store.steampowered.com/app/1665460/",
        "developer": "KONAMI",
        "publisher": "KONAMI",
        "release_date": date(2021, 9, 29),
        "description": "Build a football team, play against AI or other players, and take part in regularly updated events.",
        "genres": ["Sports", "Simulation", "Free to Play"],
    },
    {
        "title": "Palia",
        "steam_url": "https://store.steampowered.com/app/2707930/",
        "developer": "Singularity 6 Corporation",
        "publisher": "Singularity 6 Corporation",
        "release_date": date(2024, 3, 25),
        "description": "Explore a welcoming fantasy world, craft, farm, decorate a home, and play alongside friends in a cozy life sim.",
        "genres": ["Adventure", "Casual", "Simulation", "RPG"],
    },
    {
        "title": "Hollow Knight: Silksong",
        "steam_url": "https://store.steampowered.com/app/1030300/",
        "developer": "Team Cherry",
        "publisher": "Team Cherry",
        "release_date": date(2025, 9, 4),
        "description": "Explore a hand-drawn kingdom, battle its creatures, and uncover secrets while climbing toward its summit.",
        "price": "615.00",
        "genres": ["Action", "Adventure", "Indie", "Platformer"],
    },
    {
        "title": "Hades II",
        "steam_url": "https://store.steampowered.com/app/1145350/",
        "developer": "Supergiant Games",
        "publisher": "Supergiant Games",
        "release_date": date(2025, 9, 25),
        "description": "Battle beyond the Underworld in a myth-inspired action roguelike with evolving runs and a continuing story.",
        "price": "910.00",
        "genres": ["Action", "RPG", "Roguelike"],
    },
    {
        "title": "Forza Horizon 5",
        "steam_url": "https://store.steampowered.com/app/1551360/",
        "developer": "Playground Games",
        "publisher": "Xbox Game Studios",
        "release_date": date(2021, 11, 8),
        "description": "Drive and collect cars across an open-world version of Mexico, taking on races, events, and shared challenges.",
        "price": "2999.00",
        "genres": ["Racing", "Adventure", "Simulation"],
    },
    {
        "title": "Monster Hunter Wilds",
        "steam_url": "https://store.steampowered.com/app/2246340/",
        "developer": "CAPCOM Co., Ltd.",
        "publisher": "CAPCOM Co., Ltd.",
        "release_date": date(2025, 2, 27),
        "description": "Track powerful monsters across changing environments, prepare your gear, and hunt alone or with a team.",
        "price": "1790.00",
        "genres": ["Action", "Adventure", "RPG"],
    },
    {
        "title": "Split Fiction",
        "steam_url": "https://store.steampowered.com/app/2001120/",
        "developer": "Hazelight Studios",
        "publisher": "Electronic Arts",
        "release_date": date(2025, 3, 6),
        "description": "A cooperative adventure that sends two players through changing science-fiction and fantasy worlds.",
        "price": "2499.00",
        "genres": ["Action", "Adventure", "Co-op"],
    },
    {
        "title": "DAVE THE DIVER",
        "steam_url": "https://store.steampowered.com/app/1868140/",
        "developer": "MINTROCKET",
        "publisher": "MINTROCKET",
        "release_date": date(2023, 6, 28),
        "description": "Explore the Blue Hole by day, then help run a sushi restaurant at night in a casual adventure RPG.",
        "price": "615.00",
        "genres": ["Adventure", "Casual", "RPG", "Simulation"],
    },
    {
        "title": "Portal 2",
        "steam_url": "https://store.steampowered.com/app/620/",
        "developer": "Valve",
        "publisher": "Valve",
        "release_date": date(2011, 4, 18),
        "description": "Solve physics-based puzzles with a portal device in a story-driven campaign or a separate co-op mode.",
        "price": "335.00",
        "genres": ["Puzzle", "Platformer", "Co-op"],
    },
    {
        "title": "It Takes Two",
        "steam_url": "https://store.steampowered.com/app/1426210/",
        "developer": "Hazelight Studios",
        "publisher": "Electronic Arts",
        "release_date": date(2021, 3, 25),
        "description": "A two-player cooperative adventure built around puzzles, platforming, and changing gameplay challenges.",
        "price": "1799.00",
        "genres": ["Action", "Adventure", "Co-op"],
    },
    {
        "title": "Celeste",
        "steam_url": "https://store.steampowered.com/app/504230/",
        "developer": "Maddy Makes Games Inc.; Extremely OK Games, Ltd.",
        "publisher": "Maddy Makes Games Inc.",
        "release_date": date(2018, 1, 25),
        "description": "Help Madeline climb a challenging mountain through carefully designed platforming levels and hidden paths.",
        "price": "625.00",
        "genres": ["Action", "Adventure", "Indie", "Platformer"],
    },
    {
        "title": "Cuphead",
        "steam_url": "https://store.steampowered.com/app/268910/",
        "developer": "Studio MDHR Entertainment Inc.",
        "publisher": "Studio MDHR Entertainment Inc.",
        "release_date": date(2017, 9, 29),
        "description": "A hand-drawn run-and-gun game focused on challenging boss battles, with local co-op available.",
        "price": "499.95",
        "genres": ["Action", "Indie", "Platformer"],
    },
    {
        "title": "THE FINALS",
        "steam_url": "https://store.steampowered.com/app/2073850/",
        "developer": "Embark Studios",
        "publisher": "Embark Studios",
        "release_date": date(2023, 12, 7),
        "description": (
            "Compete in a fast-paced team shooter set inside destructible game-show "
            "arenas. Coordinate with your team, reshape the battlefield, and try to "
            "leave with the prize."
        ),
        "genres": ["Action", "Shooter", "Team-Based", "Free to Play"],
    },
    {
        "title": "Path of Exile",
        "steam_url": "https://store.steampowered.com/app/238960/",
        "developer": "Grinding Gear Games",
        "publisher": "Grinding Gear Games",
        "release_date": date(2013, 10, 23),
        "description": (
            "Build an exile's character through a dark fantasy action RPG. Explore "
            "Wraeclast, discover equipment, and shape a play style through a deep "
            "skill system."
        ),
        "genres": ["Action", "Adventure", "RPG", "Free to Play"],
    },
    {
        "title": "VRChat",
        "steam_url": "https://store.steampowered.com/app/438100/",
        "developer": "VRChat Inc.",
        "publisher": "VRChat Inc.",
        "release_date": date(2017, 2, 1),
        "description": (
            "Visit community-built virtual worlds, play social games, and create "
            "custom spaces and avatars with other players."
        ),
        "genres": ["Adventure", "Casual", "Simulation", "Free to Play"],
    },
    {
        "title": "Once Human",
        "steam_url": "https://store.steampowered.com/app/2139460/",
        "developer": "Starry Studio",
        "publisher": "Starry Studio, NetEase Games",
        "release_date": date(2024, 7, 9),
        "description": (
            "Explore a strange post-apocalyptic world, gather supplies, build a "
            "base, and take on missions alone or with friends."
        ),
        "genres": ["Action", "Adventure", "Survival", "Free to Play"],
    },
    {
        "title": "Delta Force",
        "steam_url": "https://store.steampowered.com/app/2507950/",
        "developer": "Team Jade",
        "publisher": "TiMi Studio Group",
        "release_date": date(2024, 12, 4),
        "description": (
            "Join large-scale tactical matches or squad up for extraction missions. "
            "Choose an operator, prepare your equipment, and adapt to each objective."
        ),
        "genres": ["Action", "Shooter", "Team-Based", "Free to Play"],
    },
    {
        "title": "Throne and Liberty",
        "steam_url": "https://store.steampowered.com/app/2429640/",
        "developer": "NC, FirstSpark Games",
        "publisher": "Amazon Game Studios",
        "release_date": date(2024, 10, 1),
        "description": (
            "Explore the fantasy world of Solisium, take on group dungeons, and "
            "team up with a guild for large-scale PvE and PvP battles."
        ),
        "genres": ["Action", "Adventure", "RPG", "Free to Play"],
    },
    {
        "title": "Albion Online",
        "steam_url": "https://store.steampowered.com/app/761890/",
        "developer": "Sandbox Interactive GmbH",
        "publisher": "Sandbox Interactive GmbH",
        "release_date": date(2017, 7, 17),
        "description": (
            "Gather, craft, trade, and explore a shared fantasy world where your "
            "equipment helps define your role and play style."
        ),
        "genres": ["Adventure", "RPG", "Strategy", "Free to Play"],
    },
    {
        "title": "World of Tanks Blitz",
        "steam_url": "https://store.steampowered.com/app/444200/",
        "developer": "Wargaming Group Limited",
        "publisher": "Wargaming Group Limited",
        "release_date": date(2016, 11, 9),
        "description": (
            "Build a collection of armored vehicles and join quick 7v7 team battles. "
            "Choose a tank that suits your tactics and work with your squad."
        ),
        "genres": ["Action", "Simulation", "Strategy", "Free to Play"],
    },
    {
        "title": "MapleStory",
        "steam_url": "https://store.steampowered.com/app/216150/",
        "developer": "NEXON Korea Corporation",
        "publisher": "Nexon America Inc.",
        "release_date": date(2012, 8, 9),
        "description": (
            "Create a hero and explore Maple World in a colorful side-scrolling "
            "online RPG with quests, character classes, and cooperative adventures."
        ),
        "genres": ["Action", "Adventure", "RPG", "Free to Play"],
    },
    {
        "title": "OpenTTD",
        "steam_url": "https://store.steampowered.com/app/1536610/",
        "developer": "OpenTTD",
        "publisher": "OpenTTD",
        "release_date": date(2004, 3, 14),
        "description": (
            "Design a transport company by connecting towns and industries with "
            "roads, railways, ships, and aircraft in an open-ended management sim."
        ),
        "genres": ["Casual", "Simulation", "Strategy", "Free to Play"],
    },
    {
        "title": "Subnautica",
        "steam_url": "https://store.steampowered.com/app/264710/",
        "developer": "Unknown Worlds Entertainment",
        "publisher": "Unknown Worlds Entertainment",
        "release_date": date(2018, 1, 23),
        "description": (
            "Explore an alien ocean, collect materials, craft diving gear, and build "
            "underwater habitats while uncovering the planet's mysteries."
        ),
        "price": "1375.00",
        "genres": ["Adventure", "Indie", "Survival", "Open World"],
    },
    {
        "title": "Euro Truck Simulator 2",
        "steam_url": "https://store.steampowered.com/app/227300/",
        "developer": "SCS Software",
        "publisher": "SCS Software",
        "release_date": date(2012, 10, 18),
        "description": (
            "Drive long-haul routes across Europe, grow a delivery business, and "
            "build a fleet of trucks in a detailed driving simulation."
        ),
        "price": "684.99",
        "genres": ["Indie", "Simulation", "Driving"],
    },
    {
        "title": "Raft",
        "steam_url": "https://store.steampowered.com/app/648800/",
        "developer": "Redbeet Interactive",
        "publisher": "Axolot Games",
        "release_date": date(2022, 6, 20),
        "description": (
            "Survive at sea alone or with friends by collecting floating supplies, "
            "expanding your raft, and exploring islands and story locations."
        ),
        "price": "599.00",
        "genres": ["Adventure", "Indie", "Simulation", "Survival"],
    },
    {
        "title": "Hades",
        "steam_url": "https://store.steampowered.com/app/1145360/",
        "developer": "Supergiant Games",
        "publisher": "Supergiant Games",
        "release_date": date(2020, 9, 17),
        "description": (
            "Battle through the Underworld in a fast-paced action roguelike. Each "
            "attempt brings new combinations of abilities, characters, and story."
        ),
        "price": "765.00",
        "genres": ["Action", "Indie", "RPG", "Roguelike"],
    },
    {
        "title": "Slay the Spire",
        "steam_url": "https://store.steampowered.com/app/646570/",
        "developer": "Mega Crit",
        "publisher": "Mega Crit",
        "release_date": date(2019, 1, 23),
        "description": (
            "Build a deck as you climb a changing tower, choose a path through its "
            "encounters, and discover cards and relics for each run."
        ),
        "price": "780.00",
        "genres": ["Indie", "Strategy", "Card Game", "Roguelike"],
    },
    {
        "title": "Human: Fall Flat",
        "steam_url": "https://store.steampowered.com/app/477160/",
        "developer": "No Brakes Games",
        "publisher": "Curve Games",
        "release_date": date(2016, 7, 22),
        "description": (
            "Solve playful physics puzzles across floating dreamlike levels, alone "
            "or with friends in online and local multiplayer."
        ),
        "price": "449.95",
        "genres": ["Adventure", "Casual", "Puzzle", "Co-op"],
    },
    {
        "title": "A Short Hike",
        "steam_url": "https://store.steampowered.com/app/1055540/",
        "developer": "adamgryu",
        "publisher": "adamgryu",
        "release_date": date(2019, 7, 30),
        "description": (
            "Hike, climb, and glide through a peaceful mountain park. Explore at your "
            "own pace, meet other hikers, and find a path to the summit."
        ),
        "price": "249.95",
        "genres": ["Adventure", "Indie", "Casual", "Exploration"],
    },
    {
        "title": "PowerWash Simulator",
        "steam_url": "https://store.steampowered.com/app/1290000/",
        "developer": "FuturLab",
        "publisher": "FuturLab",
        "release_date": date(2022, 7, 14),
        "description": (
            "Take on cleaning jobs around Muckingham, upgrade your equipment, and "
            "wash away grime in a relaxing first-person simulation."
        ),
        "price": "1180.00",
        "genres": ["Casual", "Simulation", "First-Person"],
    },
    {
        "title": "Overcooked! 2",
        "steam_url": "https://store.steampowered.com/app/728880/",
        "developer": "Ghost Town Games Ltd., Team17",
        "publisher": "Team17",
        "release_date": date(2018, 8, 7),
        "description": (
            "Team up in a chaotic cooking game. Prepare dishes and serve customers "
            "while kitchens shift, split apart, and add new obstacles."
        ),
        "price": "795.00",
        "genres": ["Action", "Casual", "Co-op", "Party Game"],
    },
    {
        "title": "House Flipper",
        "steam_url": "https://store.steampowered.com/app/613100/",
        "developer": "Empyrean",
        "publisher": "Frozen District",
        "release_date": date(2018, 5, 17),
        "description": (
            "Buy homes that need work, clean and renovate them, then furnish and "
            "sell each property as you grow a small house-flipping business."
        ),
        "price": "589.00",
        "genres": ["Casual", "Simulation", "Building"],
    },
]


class Command(BaseCommand):
    help = "Add missing games to the Steam catalog without changing existing records."

    def handle(self, *args, **options):
        added = 0
        existing = 0

        for entry in STEAM_GAMES:
            game = Game.objects.filter(steam_url=entry["steam_url"]).first()
            if game is None:
                game = Game.objects.filter(title__iexact=entry["title"]).first()

            if game is not None:
                existing += 1
                continue

            genres = [Genre.objects.get_or_create(name=name)[0] for name in entry["genres"]]
            game = Game(title=entry["title"])

            game.title = entry["title"]
            game.description = entry["description"]
            game.developer = entry["developer"]
            game.publisher = entry["publisher"]
            game.release_date = entry.get("release_date")
            game.price = entry.get("price", "0")
            game.steam_url = entry["steam_url"]
            game.trailer_url = entry.get("trailer_url", "")
            game.is_published = True
            game.save()
            game.genres.set(genres)

            added += 1

        self.stdout.write(self.style.SUCCESS(
            f"Steam catalog ready: {added} games added, {existing} already existed."
        ))
