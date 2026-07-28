import os
from datetime import datetime, timezone, timedelta

from dotenv import load_dotenv
from supabase import create_client


load_dotenv()


SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


def get_supabase_client():

    if not SUPABASE_URL or not SUPABASE_KEY:

        raise ValueError(
            "Supabase credentials are missing. "
            "Check your .env file."
        )

    return create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )


# ---------------------------------------------------
# COLLABORATION MESSAGES
# ---------------------------------------------------

def get_messages():

    supabase = get_supabase_client()

    response = (
        supabase
        .table("collaboration_messages")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return response.data


def add_message(username, message):

    supabase = get_supabase_client()

    response = (
        supabase
        .table("collaboration_messages")
        .insert({
            "username": username,
            "message": message
        })
        .execute()
    )

    return response.data


# ---------------------------------------------------
# ACTIVE ANALYSTS
# ---------------------------------------------------

def register_analyst(username):

    supabase = get_supabase_client()

    # Check if analyst already exists
    existing = (
        supabase
        .table("active_analysts")
        .select("*")
        .eq("username", username)
        .execute()
    )

    if existing.data:

        analyst_id = existing.data[0]["id"]

        response = (
            supabase
            .table("active_analysts")
            .update({
                "last_seen": datetime.now(timezone.utc).isoformat()
            })
            .eq("id", analyst_id)
            .execute()
        )

        return response.data

    else:

        response = (
            supabase
            .table("active_analysts")
            .insert({
                "username": username,
                "last_seen": datetime.now(timezone.utc).isoformat()
            })
            .execute()
        )

        return response.data


def get_active_analysts():

    supabase = get_supabase_client()

    response = (
        supabase
        .table("active_analysts")
        .select("*")
        .execute()
    )

    analysts = response.data

    # Current time
    now = datetime.now(timezone.utc)

    active_analysts = []

    for analyst in analysts:

        try:

            last_seen = datetime.fromisoformat(
                analyst["last_seen"].replace(
                    "Z",
                    "+00:00"
                )
            )

            # Consider active if seen within last 5 minutes
            if now - last_seen < timedelta(minutes=5):

                active_analysts.append(
                    analyst
                )

        except Exception:

            continue

    return active_analysts


def update_analyst_presence(username):

    supabase = get_supabase_client()

    response = (
        supabase
        .table("active_analysts")
        .update({
            "last_seen": datetime.now(
                timezone.utc
            ).isoformat()
        })
        .eq("username", username)
        .execute()
    )

    return response.data