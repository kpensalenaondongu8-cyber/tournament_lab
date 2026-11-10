import json
from tournament.standings import calculate_standings

def display_champion():
    table = calculate_standings()
    
    if not table:
        return "No teams registered in the tournament."

    with open("tournament.json", "r") as file:
        data = json.load(file)
    
    fixtures_list = data.get("fixtures")
    total_fixtures = len(fixtures_list)
    
    played_count = 0
    for match in fixtures_list:
        if match.get("status") == "played" or (match.get("home_score") is not None and match.get("away_score") is not None):
            played_count += 1

    if total_fixtures == 0:
        return "No fixtures have been scheduled yet."
        
    if played_count < total_fixtures:
        remaining = total_fixtures - played_count
        return f"Tournament is still ongoing. {remaining} match(es) remaining before a champion can be crowned."

    champion = table[0]

    border = "=" * 40
    announcement = [
        border,
        "🏆 TOURNAMENT CHAMPION 🏆".center(40),
        border,
        f"Congratulations to {champion['name'].upper()}!".center(40),
        "",
        f"Final Record:".center(40),
        f"Points: {champion['PTS']} | GD: {champion['GD']:+} | GF: {champion['GF']}".center(40),
        border
    ]
    
    return "\n".join(announcement)
