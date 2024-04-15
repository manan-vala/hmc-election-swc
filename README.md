# HMC Elections 2023

## Installation Guides:
1. Inside terminal, run `pip install -r requirements_prod.txt`
2. Create a `.env` file and add:
   - `BASE_URL='hmc_elections'`
   - `DJANGO_DEBUG=True` (Only in Development phase, For Production change it to false)
3. Setup virtual environment (For Linux Users, Google for Windows):
   - `python -m venv venv`
   - `source venv/bin/activate`
4. Run Migrations and then the server.

## HMC Portal Workflow:

### Admin Role:
- Create Superuser to login to Django admin.
- Inside the Admin Panel setup:
  - **Settings model (election_start_time, election_end_time, public_key)**
  - **Hostels model**
  - **Review Categories model**
- Login to Portal and go to API endpoint `BASE_URL/upload_voters` (Can be accessed only through superuser status) to upload Voters Data in CSV format.
- Similarly, go to API endpoint `BASE_URL/upload_candidates` (Can be accessed only through superuser status) to upload candidates Data in CSV format.
- For voters, there will be separate CSV files for each hostel whereas for candidates there will be only one single file to be uploaded.
- To decrypt votes, go to API endpoint `BASE_URL/privatekey` (Can be accessed only through superuser status).
- Provide the private key generated along with public key from here `https://travistidwell.com/jsencrypt/demo/`

### Student Role:
- Students select their hostel from dropdown and then login using their outlook IDs to proceed to vote.
- Students can either give a vote to a candidate or select NOTA for each position and then press SUBMIT for that position.
- The Submit button saves the response of the voter for that candidate which can be changed afterward too.
- Once responses for all of the positions are submitted, voters will be redirected to the review page where they can see their choices and change if needed.
- After submission through the review page is made, voter's choices cannot be changed again, and the votes will be encrypted.
### Changes Made for 2024:
- Captcha & Iris Verification removed.
- Frontend Changed.
- Fixed upload_voters to save multiple voters simultaneously.
- Fixed some Frontend bug.
### For Deployment:
- Since this portal doesn't contain separate files for CSS/JS, Setup **STATIC_ROOT = os.path.join(BASE_DIR, 'static')** in **settings.py** and run `python manage.py collectstatic`.
- The collectstatic command need not to be run separately as it has been defined in `scripts/migrate_and_run`. This will automatically run when docker compose command is executed.
