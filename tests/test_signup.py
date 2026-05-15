def test_signup_adds_participant_to_activity(client):
    activity_name = "Chess Club"
    new_email = "new.student@mergington.edu"

    response = client.post(f"/activities/{activity_name}/signup", params={"email": new_email})

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {new_email} for {activity_name}"

    activities_response = client.get("/activities")
    participants = activities_response.json()[activity_name]["participants"]
    assert new_email in participants


def test_signup_returns_404_for_unknown_activity(client):
    response = client.post(
        "/activities/Unknown%20Activity/signup",
        params={"email": "someone@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_signup_returns_400_for_duplicate_participant(client):
    duplicate_email = "michael@mergington.edu"

    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": duplicate_email},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"


def test_signup_allows_over_capacity_with_current_behavior(client):
    activity_name = "Art Club"
    initial_response = client.get("/activities")
    activity = initial_response.json()[activity_name]

    initial_count = len(activity["participants"])
    max_participants = activity["max_participants"]
    signups_to_exceed_capacity = (max_participants - initial_count) + 1

    for index in range(signups_to_exceed_capacity):
        email = f"overflow-{index}@mergington.edu"
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email},
        )
        assert response.status_code == 200

    final_response = client.get("/activities")
    final_activity = final_response.json()[activity_name]
    assert len(final_activity["participants"]) == max_participants + 1