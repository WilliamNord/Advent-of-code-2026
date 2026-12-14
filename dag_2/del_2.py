waypoints = ["r", "o", "y", "g", "b", "v"]

inputs = "bbgorbobbobvbbrgrvrroovoovvgggooovbogboobvoogroorrvbgborgrorroogboobvoboroovrobbovgbovrborooroboorobgoorrbbvoobboogrrvbrgbvoboogbvbvrboroogovrgggrorgbooogboogrrovooovbbogvorbgobgrvggbogbvorvvgbbboborbbgovroogoogoorgoovgbgbvrorrorbovrogrgvrrooogoooggvoovovborgogroboorbbgggrooroorrorbgobrbrgbbogbrbogrrorgrvrroovvbbobgbogoorggborooooogbgvrbobbooovrgrbvrorgovbovbgbvggrogrrbgovvrgbovorvgbgovoooogrobggbrvgrrgrobgorbrvoogrogooboobrrgobbrbgoorvbrogvbgrbbbbgbobgbbgovbvogorbbboobvvvooobrogvgovvboggrrvborobrbrgrrrrgrrggobgbobbggroorogoobrbbrbobbbbggrgorooggrgroorobbrgvrorbbbbovbrgrbroogoobobbboggvobrrobrovgvrbvgroorgbgogovrorbvvbobbbobvggrrborgbrvovvvgvorbobgboobbbbgoorboggrobrbrggvgrbvbgbvvrggobvoororobgbvrgbgbbooooobbooborrogggorovgbbobgbbvrggovogobboobgrrrbbgborbbrvgrbbvvvbgbrvooooororobobvgrovogvrvogoogbvoobrgrovboobrbgovboboboobgbvvoorbogbggbbvrovrgggovrbovogggovbggboobbbgggrobobgobbvoorborbooogvbvvgbgrogrrrbobggvvgoorrvrooobroboroorobgbogrgorbgvbgogogvboooobrrrrogrggrvrbovobogbvoboogovbbrobobbggv"


def get_Dist_to(current, to):
    current_waypoint = waypoints.index(current)
    to_waypoint = waypoints.index(to)
    distance = to_waypoint - current_waypoint
    if distance < 0:
        distance = len(waypoints) - abs(distance)
    if distance == 0:
        distance = 6
    return distance


test = "roygbvroygbvroygbv"

current = "r"


def get_total_distance(inputs, startingpoint):
    total = 0
    current = startingpoint

    remaining = list(inputs)

    while remaining:
        best_move = max(remaining, key=lambda waypoint: get_Dist_to(current, waypoint))

        distance = get_Dist_to(current, best_move)

        total += distance

        current = best_move

        remaining.remove(best_move)

    print(total)

get_total_distance(inputs, current)


