import os.path
from dotenv import load_dotenv

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

load_dotenv()

SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
SHEET_NAME = os.getenv("SHEET_NAME")

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets"
]


def get_sheets_service():
    creds = None

    if os.path.exists("token_sheets.json"):
        creds = Credentials.from_authorized_user_file(
            "token_sheets.json",
            SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(
                host="0.0.0.0",
                port=8080,
                open_browser=False
            )

        with open("token_sheets.json", "w") as token:
            token.write(creds.to_json())

    return build("sheets", "v4", credentials=creds)


def get_asin_rows():
    service = get_sheets_service()

    range_name = f"{SHEET_NAME}!A2:A"

    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name
    ).execute()

    values = result.get("values", [])

    asin_rows = []

    for index, row in enumerate(values, start=2):
        if not row:
            continue

        asin = row[0]

        if asin:
            asin_rows.append({
                "row_number": index,
                "asin": asin
            })

    return asin_rows


def update_product_row(row_number: int, product: dict):
    service = get_sheets_service()

    range_name = f"{SHEET_NAME}!B{row_number}:F{row_number}"

    values = [[
        product.get("title", ""),
        product.get("price", ""),
        product.get("offer_count", ""),
        product.get("sales_rank", ""),
        product.get("updated_at", "")
    ]]

    body = {
        "values": values
    }

    service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption="USER_ENTERED",
        body=body
    ).execute()

def update_products(products: list[dict]):
    service = get_sheets_service()

    range_name = f"{SHEET_NAME}!A2:G"

    values = []

    for product in products:
        values.append([
            product.get("id", ""),
            product.get("title", ""),
            product.get("price", ""),
            product.get("category", ""),
            product.get("rate", ""),
            product.get("count", ""),
            product.get("updated_at", "")
        ])

    body = {
        "values": values
    }

    service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption="USER_ENTERED",
        body=body
    ).execute()