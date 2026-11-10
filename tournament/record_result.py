import json

def record_result(fix_id, new_homescore, new_away_score):
    with open("tournament.json", "r") as file:
        data = json.load(file)
        
        result = data.get('fixtures')
        id_found = True

        for results in result:
            if results['id'] == fix_id:
               results['home_score']= new_homescore
               results['away_score'] = new_away_score
               break
            
        if not id_found:
            return "id not found"
        with open("tournament.json", "w") as file:
            json.dump(data, file, indent=4)