# Step 1 Create a monorepo project structure with separate frontend and backend folders
# Step 2 Initialize the frontend using plain HTML, CSS, and JavaScript

# Step 3 to Step 6 Instructions

## Step 3: Initialize the Backend Using Python Flask

Inside the existing `backend` folder, initialize a Python Flask backend project with a clean and scalable structure.

### Requirements

Create the following folder structure inside `backend`:

backend/
│
├── app/
│   ├── __init__.py
│   ├── routes/
│   ├── controllers/
│   ├── services/
│   ├── models/
│   ├── utils/
│   ├── config/
│   └── database/
│
├── venv/
├── run.py
├── requirements.txt
└── .env

### Tasks

1. Create and activate a Python virtual environment named `venv`
2. Install Flask and required backend dependencies
3. Generate a `requirements.txt` file
4. Create a minimal Flask application entry structure
5. Configure Flask app initialization using the application factory pattern
6. Create a working `run.py` file that starts the Flask development server
7. Ensure the Flask server runs successfully without errors

### Required Dependencies

Install the following packages:

- flask
- flask-cors
- python-dotenv
- pymongo

Update `requirements.txt` accordingly.

---

## Step 4: Configure Python Virtual Environment and Install Flask Dependencies

### Requirements

1. Create a dedicated Python virtual environment inside `backend/venv`
2. Ensure all backend dependencies are installed only inside the virtual environment
3. Add proper `.gitignore` entries to ignore:
   - `venv/`
   - `.env`
   - `__pycache__/`
   - `.pytest_cache/`

### Tasks

1. Create activation instructions for Windows inside a backend README comment block
2. Verify dependency installation by importing all installed modules successfully
3. Ensure `pip freeze > requirements.txt` generates a valid dependency list

---

## Step 5: Configure Environment Variable Support in the Backend

### Requirements

Use `python-dotenv` to load environment variables from a `.env` file.

### Tasks

1. Create `.env` inside the `backend` root
2. Create a centralized configuration module inside:
   `app/config/`
3. Load all environment variables through the configuration module
4. Do not hardcode secrets or database URLs anywhere in the codebase
5. Ensure Flask loads environment variables automatically during startup

### Environment Variables

Add the following variables inside `.env`:

FLASK_ENV=development
FLASK_DEBUG=True
HOST=0.0.0.0
PORT=5000
MONGO_URI=mongodb://localhost:27017/affiliator

### Expected Result

The Flask app should successfully read environment variables and use them during runtime.

---

## Step 6: Setup Git and Create .gitignore Files

### Requirements

Create proper `.gitignore` files for both root-level and backend-specific development artifacts.

### Tasks

1. Ensure Git is initialized at the project root
2. Create or update the root `.gitignore`
3. Add ignore rules for:
   - Python cache files
   - virtual environments
   - `.env`
   - OS-generated files
   - editor configuration files
4. Ensure no unnecessary generated files are tracked by Git

### Required Ignore Rules

Include ignore rules for:

__pycache__/
*.pyc
venv/
.env
.DS_Store
Thumbs.db
.vscode/
.idea/

### Validation

1. Run the Flask server successfully
2. Verify environment variables load correctly
3. Verify ignored files do not appear in Git tracking
4. Verify backend structure matches the required architecture

# Step 7: Setup MongoDB Database Connection in Flask

## Objective
Establish a stable and reusable MongoDB connection for the Flask backend using PyMongo and environment-based configuration.

---

## Requirements

### 1. Database Configuration Module
Create a dedicated database configuration file inside:

backend/app/database/mongo.py

This file must:
- Read MongoDB URI from environment variables
- Initialize MongoDB client using `pymongo.MongoClient`
- Provide a reusable database connection object

---

### 2. Environment Usage
Ensure MongoDB connection uses:

MONGO_URI from `.env`

Example:
mongodb://localhost:27017/affiliator

---

### 3. Connection Initialization Rules
- Create MongoClient only once (singleton behavior)
- Reuse the same client across the application
- Do not create multiple connections per request

---

### 4. Database Access Pattern
Expose a function:

get_db()

That returns:
- The active database instance (`affiliator` database)

---

### 5. Flask Integration
Modify `app/__init__.py` to:
- Initialize database connection during app startup
- Make DB accessible to routes/services

---

### 6. Validation Requirements
Ensure:
- Flask starts without MongoDB errors
- Connection is successfully established at startup
- A test query can be executed on a sample collection

---

# Step 8: Create MongoDB Collections and Backend Data Layer Structure

## Objective
Define and standardize MongoDB collections and create a structured data access layer for the application.

---

## Required Collections

Create the following collections inside MongoDB:

1. products
2. categories
3. affiliate_links
4. price_history
5. clicks
6. users (future use, optional for MVP)

---

## Data Layer Structure

Inside backend/app/models/, create model service files (not strict ORM, but structured access logic):

### Required Files

- product_model.py
- category_model.py
- affiliate_model.py
- click_model.py
- price_model.py

---

## Responsibilities of Model Layer

Each model file must:

### 1. Encapsulate DB Operations
- Create functions for CRUD operations only for that entity
- Example:
  - create_product()
  - get_product_by_id()
  - update_product()
  - delete_product()

---

### 2. Use Central DB Connection
- All models must import database using:
  get_db() from database/mongo.py

---

### 3. Standardize Data Format

### Product Schema (Mandatory Base Structure)

Each product document must follow:

{
  "title": string,
  "description": string,
  "images": [string],
  "price": number,
  "original_price": number,
  "currency": string,
  "rating": number,
  "review_count": number,
  "platform": string,
  "category_id": string,
  "affiliate_url": string,
  "created_at": datetime,
  "updated_at": datetime
}

---

### Click Schema

{
  "product_id": string,
  "affiliate_url": string,
  "timestamp": datetime,
  "user_agent": string,
  "referrer": string
}

---

### Price History Schema

{
  "product_id": string,
  "price": number,
  "timestamp": datetime,
  "platform": string
}

---

## Data Integrity Rules

- Always validate required fields before inserting
- Never insert duplicate products without checking (use title + platform match logic or external_id if available)
- Always update `updated_at` on modification

---

## Backend Service Layer Rule

- Models only handle DB operations
- Business logic must be kept in `services/` layer (do not mix responsibilities)

---

## Validation Checklist

Ensure:
- MongoDB collections are created automatically on first insert
- Product insertion works correctly
- Retrieval queries return correct structured data
- No direct DB queries exist in route handlers
- Model layer is fully reusable and cleanly separated

# Step 9 to Step 11 Instructions

---

# Step 9: Setup Flask Application Structure with Blueprints

## Objective
Organize the Flask backend into a modular and scalable structure using Blueprints.

---

## Requirements

### 1. Create Blueprint Structure

Inside `backend/app/routes/`, create the following files:

- product_routes.py
- category_routes.py
- search_routes.py
- affiliate_routes.py
- click_routes.py

---

### 2. Blueprint Initialization Rules

Each route file must:
- Define a Flask Blueprint
- Use a consistent naming pattern

Example:
product_bp = Blueprint("product_bp", __name__)

---

### 3. Register Blueprints

In `app/__init__.py`:
- Import all route blueprints
- Register them with Flask app instance

Example routes prefix structure:

- /api/products
- /api/categories
- /api/search
- /api/affiliate
- /api/clicks

---

### 4. Separation Rule

- Routes must NOT contain business logic
- Routes must only:
  - Receive request
  - Call service layer
  - Return response

---

### Validation

Ensure:
- All blueprints are registered successfully
- No circular imports
- Server starts without routing errors

---

# Step 10: Setup Express Flask Middleware, CORS, JSON Handling, and Error Handling

## Objective
Configure global middleware and request/response handling for Flask.

---

## Requirements

### 1. CORS Setup

Install and configure:

flask-cors

Enable CORS for all routes:

- Allow all origins during development
- Restrict later in production

---

### 2. JSON Handling

Ensure:
- All requests and responses use JSON format
- Set proper headers automatically

---

### 3. Global Error Handler

Create centralized error handling in:

backend/app/utils/error_handler.py

Must handle:
- 400 Bad Request
- 404 Not Found
- 500 Internal Server Error

Return format:

{
  "success": false,
  "error": "error message"
}

---

### 4. Request Logging Middleware

Implement simple middleware to log:
- Request path
- Method
- Timestamp

---

### 5. Flask App Integration

In `app/__init__.py`:
- Register CORS
- Register error handler
- Register middleware

---

### Validation

Ensure:
- API errors return consistent JSON format
- CORS works for frontend requests
- Logs appear in console for each request

---

# Step 11: Create REST APIs for Products, Categories, Search, and Affiliate Redirects

## Objective
Build core REST API endpoints for MVP functionality.

---

## API Structure Rules

All APIs must follow:

/api/<resource>/<action>

All responses must follow format:

{
  "success": true,
  "data": {},
  "message": ""
}

---

# 1. Product APIs

File: `product_routes.py`

### Endpoints

- GET /api/products
  - Fetch all products

- GET /api/products/<id>
  - Fetch single product

- POST /api/products
  - Add new product (admin use)

- PUT /api/products/<id>
  - Update product

- DELETE /api/products/<id>
  - Delete product

---

# 2. Category APIs

File: `category_routes.py`

### Endpoints

- GET /api/categories
  - Fetch all categories

- POST /api/categories
  - Add category

---

# 3. Search API

File: `search_routes.py`

### Endpoint

- GET /api/search?q=<query>

### Requirements

- Search across:
  - product title
  - description
  - category name
- Use MongoDB text search or regex fallback

---

# 4. Affiliate Redirect API

File: `affiliate_routes.py`

### Endpoint

- GET /api/redirect/<product_id>

### Logic

1. Fetch product by ID
2. Extract affiliate URL
3. Store click event in clicks collection
4. Redirect user to affiliate URL

---

# 5. Click Tracking API (Optional for MVP but included here)

File: `click_routes.py`

### Endpoint

- POST /api/clicks

### Stores:
- product_id
- timestamp
- referrer
- user-agent

---

## Service Layer Rule

All APIs must:
- Call service layer functions
- Never directly access MongoDB in routes

---

## Validation Checklist

Ensure:
- All endpoints return JSON responses
- Affiliate redirects work correctly
- Search returns relevant results
- Product CRUD operations work
- Click tracking stores data successfully

# Step 12 to Step 14 Instructions

---

# Step 12: Create Database Operations for Products and Categories (MongoDB)

## Objective
Implement clean, reusable database operation functions for products and categories using MongoDB in the service layer.

---

## Requirements

### 1. Service Layer Structure

Inside `backend/app/services/`, create:

- product_service.py
- category_service.py

---

### 2. Rules for Service Layer

- All business logic must live here
- No direct database queries in route files
- Only service layer interacts with models/database layer

---

## Product Service Functions

Implement the following functions in `product_service.py`:

### 1. get_all_products()
- Fetch all products from MongoDB

### 2. get_product_by_id(product_id)
- Fetch single product by ID

### 3. create_product(product_data)
- Insert new product into database
- Validate required fields before insertion

### 4. update_product(product_id, update_data)
- Update product fields
- Automatically update `updated_at`

### 5. delete_product(product_id)
- Remove product from collection

### 6. search_products(query)
- Perform text search on:
  - title
  - description

---

## Category Service Functions

Implement the following functions in `category_service.py`:

### 1. get_all_categories()
- Fetch all categories

### 2. create_category(category_data)
- Insert new category
- Ensure no duplicate category names

---

## Data Validation Rules

Before inserting/updating:
- Ensure required fields exist
- Ensure correct data types
- Reject empty or null values

---

## MongoDB Rules

- Use centralized DB connection from `database/mongo.py`
- Use collection names exactly:
  - products
  - categories

---

## Validation Checklist

Ensure:
- Services return clean Python dictionaries
- No raw Flask request objects in services
- No MongoDB logic in route files
- CRUD operations work correctly
- Search function returns relevant results

---

# Step 13: Integrate First Affiliate Source API into Backend

## Objective
Connect the backend with at least one affiliate provider API (Amazon, Flipkart, or similar) to fetch product data.

---

## Requirements

### 1. Create Affiliate Integration Module

Inside `backend/app/services/`, create:

affiliate_service.py

---

### 2. API Integration Rules

- Use official affiliate API if available
- If API is not available, use structured scraping fallback (only for MVP testing)
- Never block Flask server during API calls (use async-safe logic or scheduled jobs)

---

## 3. Required Functions

### 1. fetch_affiliate_products(source)

- Input: source name (amazon, flipkart, etc.)
- Output: raw product list from affiliate provider

---

### 2. normalize_affiliate_data(raw_data)

Convert external API response into internal format:

{
  "title": "",
  "description": "",
  "images": [],
  "price": 0,
  "original_price": 0,
  "rating": 0,
  "review_count": 0,
  "platform": "",
  "affiliate_url": ""
}

---

### 3. store_affiliate_products(products)

- Store normalized products into MongoDB
- Avoid duplicates using:
  - title + platform match OR external product ID

---

## 4. Error Handling Rules

- If API fails, log error and continue server execution
- Do not crash backend due to external API failure

---

## Validation Checklist

Ensure:
- Affiliate API can be called successfully
- Data is normalized correctly
- Products are stored in MongoDB
- Duplicate entries are prevented
- Backend remains stable even if API fails

---

# Step 14: Parse Affiliate Product Responses into Internal Format

## Objective
Standardize all incoming affiliate product data into a unified internal schema.

---

## Requirements

### 1. Create Data Parser Module

Inside:

backend/app/utils/parser.py

---

### 2. Parsing Function

### parse_product_data(raw_product, source)

This function must:

- Accept raw product data from any affiliate source
- Convert it into internal schema format
- Ensure consistency across all platforms

---

## 3. Internal Product Schema (Strict Format)

All products must match:

{
  "title": string,
  "description": string,
  "images": list[string],
  "price": number,
  "original_price": number,
  "currency": string,
  "rating": number,
  "review_count": number,
  "platform": string,
  "affiliate_url": string,
  "external_id": string (optional),
  "created_at": datetime,
  "updated_at": datetime
}

---

## 4. Data Cleaning Rules

- Remove null or undefined fields
- Convert price strings to numbers
- Normalize currency format
- Ensure image list is valid
- Trim all string fields
- Handle missing ratings safely (default = 0)

---

## 5. Platform Normalization Rules

Standardize platform values:

- Amazon → "amazon"
- Flipkart → "flipkart"
- Meesho → "meesho"
- AliExpress → "aliexpress"

---

## 6. Duplicate Prevention Rule

Before storing:
- Check if product already exists using:
  - title + platform
  - OR external_id if available

---

## Validation Checklist

Ensure:
- All affiliate data is converted to same structure
- No raw API response is stored in database
- Data is clean and consistent
- Parsing works for multiple sources
- System is ready for multi-platform scaling


# Step 15 to Step 16 Instructions

---

# Step 15: Store Normalized Affiliate Product Data into MongoDB

## Objective
Persist cleaned and normalized affiliate product data into MongoDB in a consistent, deduplicated, and production-safe manner.

---

## Requirements

### 1. Create Storage Service Function

Inside:

backend/app/services/affiliate_service.py

Implement:

store_affiliate_products(products: list)

---

## 2. Storage Rules

For each product:

- Validate required fields exist:
  - title
  - price
  - affiliate_url
  - platform

- Normalize timestamps:
  - created_at = current UTC time
  - updated_at = current UTC time

---

## 3. Deduplication Logic (Critical)

Before inserting a product:

Check existence in MongoDB using:

- title (case-insensitive match)
- platform

OR

- external_id (if available)

If product exists:
- Update existing product instead of inserting duplicate
- Update:
  - price
  - original_price
  - rating
  - review_count
  - affiliate_url
  - updated_at

---

## 4. Insert Logic

If product does NOT exist:

Insert full document into:

products collection

Ensure:
- ObjectId is automatically generated
- created_at and updated_at are set

---

## 5. Batch Processing Rule

- Process products in batches (if list is large)
- Avoid blocking main thread
- Ensure partial failure does not stop entire batch

---

## 6. Error Handling

For each product:
- Wrap insert/update in try-except
- Log failed product with reason
- Continue processing remaining products

---

## 7. Performance Rules

- Use indexed fields:
  - title
  - platform
  - external_id
- Avoid repeated DB queries inside loops when possible

---

## Validation Checklist

Ensure:
- No duplicate products are created
- Existing products are updated correctly
- Partial failures do not break execution
- All timestamps are correctly stored
- Data in MongoDB remains clean and consistent

---

# Step 16: Create Scheduled Jobs for Periodic Product Updates

## Objective
Automate product data refresh from affiliate sources at scheduled intervals to keep pricing and availability up to date.

---

## Requirements

### 1. Create Scheduler Module

Inside:

backend/app/services/

Create:

scheduler_service.py

---

## 2. Choose Scheduling Mechanism

Use one of the following:

- APScheduler (preferred for Flask)
OR
- Python threading with time-based loop (simpler MVP option)

---

## 3. Scheduler Responsibilities

The scheduler must:

- Run affiliate data fetch periodically
- Trigger product ingestion pipeline
- Update existing products in database
- Avoid duplicate insertions

---

## 4. Default Schedule

Configure:

- Every 6 hours (MVP safe interval)

---

## 5. Scheduled Job Function

Create function:

run_affiliate_update_job()

This function must:

1. Call fetch_affiliate_products(source)
2. Normalize data using parser
3. Store data using store_affiliate_products()
4. Log job start and completion time
5. Handle failures without stopping scheduler

---

## 6. Background Execution Rule

- Scheduler must run in background thread
- Must NOT block Flask server startup
- Must NOT interfere with API request handling

---

## 7. Logging Requirements

Log:

- Job start timestamp
- Number of products fetched
- Number of products updated/inserted
- Errors (if any)
- Job completion timestamp

---

## 8. Multi-Source Support

Scheduler must support multiple sources:

- amazon
- flipkart
- aliexpress
- meesho

Each source can be processed sequentially or independently.

---

## 9. Failure Handling

- If one source fails, continue others
- Retry failed source in next cycle only
- Do not crash scheduler

---

## Validation Checklist

Ensure:
- Scheduler runs automatically on backend start
- Product updates occur periodically
- No duplicate data is created
- API server remains responsive during scheduled execution
- Logs provide clear debugging visibility


# Step 17 to Step 19 Instructions

---

# Step 17: Parse Affiliate Product Responses into a Normalized Internal Product Format

## Objective
Convert raw affiliate API responses into a strict, consistent internal product schema before any storage or further processing.

---

## Requirements

### 1. Create Parser Module

Create file:

backend/app/utils/parser.py

---

## 2. Core Function

Implement:

parse_affiliate_product(raw_product: dict, source: str) -> dict

---

## 3. Normalized Product Schema (Strict)

All parsed products MUST follow this structure:

{
  "title": string,
  "description": string,
  "images": list[string],
  "price": number,
  "original_price": number,
  "currency": string,
  "rating": number,
  "review_count": number,
  "platform": string,
  "affiliate_url": string,
  "external_id": string | null,
  "created_at": datetime,
  "updated_at": datetime
}

---

## 4. Parsing Rules

### Data Cleaning
- Remove null/undefined fields
- Trim all strings
- Convert price strings to float/int
- Ensure image field is always a list
- Default missing numeric fields to 0

### Platform Normalization
Standardize source values:

- amazon → "amazon"
- flipkart → "flipkart"
- meesho → "meesho"
- aliexpress → "aliexpress"

---

### Default Value Rules

If missing:
- rating = 0
- review_count = 0
- original_price = price
- currency = "INR" (or infer if available)

---

## 5. Validation Rules

Reject or skip product if:
- title is missing
- price is missing or invalid
- affiliate_url is missing

---

## 6. Output Requirement

Function must return a clean dictionary matching internal schema ONLY.

No raw API fields should remain.

---

## 7. Validation Checklist

Ensure:
- All affiliate data is normalized
- No raw API structure is passed forward
- Output is consistent across all sources
- Invalid products are safely skipped

---

# Step 18: Store Normalized Product Data into MongoDB

## Objective
Persist parsed product data into MongoDB with proper deduplication, updates, and consistency rules.

---

## Requirements

### 1. Storage Service Location

Create/modify file:

backend/app/services/affiliate_service.py

---

## 2. Main Function

Implement:

store_normalized_products(products: list[dict]) -> dict

---

## 3. Collection

Use MongoDB collection:

products

---

## 4. Deduplication Strategy (Critical)

Before inserting:

Check existence using:

- external_id (if available)
OR
- combination of (title + platform)

---

## 5. If Product Exists

Update fields ONLY:

- price
- original_price
- rating
- review_count
- affiliate_url
- images
- updated_at

DO NOT overwrite:
- created_at
- external_id (if already set)

---

## 6. If Product Does Not Exist

Insert full document with:

- created_at = current UTC time
- updated_at = current UTC time

---

## 7. Batch Processing Rules

- Process products in loop safely
- Each insert/update must be isolated (try-except per product)
- Failures must NOT stop entire batch

---

## 8. Performance Rules

- Avoid repeated DB queries where possible
- Ensure indexes exist on:
  - title
  - platform
  - external_id

---

## 9. Return Format

Function must return:

{
  "inserted": int,
  "updated": int,
  "failed": int
}

---

## 10. Validation Checklist

Ensure:
- No duplicate products are created
- Existing products are updated correctly
- Partial failures do not break execution
- Data remains clean and consistent in MongoDB

---

# Step 19: Create Scheduled Background Jobs for Periodic Product Updates

## Objective
Automate periodic fetching, parsing, and updating of affiliate product data without blocking the Flask server.

---

## Requirements

### 1. Scheduler Module

Create file:

backend/app/services/scheduler_service.py

---

## 2. Scheduling Mechanism

Use:

APScheduler (preferred)

Install dependency:
- apscheduler

---

## 3. Scheduler Initialization

Create a scheduler instance that:

- Starts when Flask app starts
- Runs in background thread
- Does NOT block API requests

---

## 4. Job Function

Implement:

run_affiliate_update_job()

This function must:

1. Fetch products from affiliate APIs:
   - amazon
   - flipkart
   - aliexpress
   - meesho

2. Parse each product using:
   parse_affiliate_product()

3. Store using:
   store_normalized_products()

---

## 5. Schedule Interval

Default configuration:

- Run every 6 hours

---

## 6. Execution Rules

- Each platform must be processed independently
- Failure in one platform must NOT stop others
- Each run must be logged

---

## 7. Logging Requirements

Log:

- Job start time
- Platform being processed
- Number of products processed
- Insert/update counts
- Errors (if any)
- Job completion time

---

## 8. Error Handling Rules

- Wrap each platform execution in try-except
- Do not crash scheduler on API failure
- Retry happens only in next scheduled cycle

---

## 9. Flask Integration

In `app/__init__.py`:

- Initialize scheduler on app startup
- Ensure single scheduler instance only

---

## 10. Validation Checklist

Ensure:
- Scheduler runs automatically on backend start
- Jobs execute at defined intervals
- Product pipeline (fetch → parse → store) works end-to-end
- Backend API remains responsive during job execution
- Logs clearly show execution flow


# Step 20 to Step 21 Instructions

---

# Step 20: Create Reusable Frontend Layout Structure (Navbar + Footer)

## Objective
Create a scalable, reusable layout system for the frontend using plain HTML, CSS, and JavaScript with a consistent design system.

---

## Requirements

### 1. Layout Architecture

Inside `frontend/`, ensure the following structure exists:

frontend/
│
├── components/
│   ├── layout/
│   ├── navbar/
│   ├── footer/
│   └── ui/
│
├── pages/
├── styles/
│   ├── base.css
│   ├── variables.css
│   ├── layout.css
│   └── components.css
│
├── utils/
│   ├── api.js
│   └── layout.js
│
└── assets/

---

## 2. Design System (Mandatory Global Standard)

Create `styles/variables.css` with:

- Color palette
- Typography scale
- Spacing system
- Border radius system
- Shadow system

Rules:
- Use CSS variables only
- No hardcoded colors in components
- Maintain consistent spacing and font usage across all UI

---

## 3. Global Layout Structure

Every page must follow:

- Navbar (top)
- Page content (dynamic)
- Footer (bottom)

No duplication of navbar/footer HTML across pages.

---

## 4. Navbar Component

Create:

components/navbar/

Files:
- navbar.html
- navbar.js
- navbar.css

### Requirements:
- Logo (click → home)
- Navigation links:
  - Home
  - Categories
  - Deals
- Search input (UI only, backend later)
- Responsive mobile menu (hamburger)
- Active route highlighting

### Behavior:
- Inject dynamically using JavaScript
- Must be reusable across all pages

---

## 5. Footer Component

Create:

components/footer/

Files:
- footer.html
- footer.js
- footer.css

### Requirements:
- Brand name
- Affiliate disclaimer
- Basic navigation links (placeholder)
- Copyright text

### Behavior:
- Dynamically injected into all pages
- Must remain consistent across all pages

---

## 6. Layout Injection System

Create:

utils/layout.js

### Responsibilities:
- Inject navbar into DOM
- Inject footer into DOM
- Ensure execution after DOMContentLoaded
- Prevent duplicate injection

---

## 7. Styling Rules

- Use modular CSS files per component
- Use CSS variables only from `variables.css`
- Ensure mobile-first responsive design
- No inline styles allowed
- Maintain consistent spacing and typography system

---

## 8. Responsiveness Rules

- Mobile (≤ 768px): stacked layout, hamburger menu
- Tablet: adaptive grid
- Desktop: full navigation visible

---

## 9. Validation Checklist

Ensure:
- Navbar and footer are reusable and not duplicated
- Layout injection works on every page
- Design system variables are used everywhere
- UI is fully responsive
- No hardcoded styling values exist
- Layout is consistent across all pages

---

# Step 21: Create Reusable UI Components Using Plain CSS and JavaScript

## Objective
Build a scalable, reusable UI component system using vanilla JavaScript and CSS while strictly following the global design system.

---

## Requirements

### 1. Component Architecture

Inside `frontend/components/ui/`, create:

- button/
- card/
- badge/
- input/
- loader/
- modal/

Each component must have:

- .html (template if needed)
- .css
- .js (if interactive behavior exists)

---

## 2. UI Design System Enforcement

All components must strictly use:

- CSS variables from `variables.css`
- Consistent spacing system
- Consistent typography scale
- Consistent border radius system
- Consistent shadow system

No exceptions.

---

## 3. Base UI Components

### A. Button Component

Requirements:
- Primary button
- Secondary button
- Disabled state
- Hover and active states
- Loading state (optional)

Rules:
- Fully reusable via class names

---

### B. Card Component

Requirements:
- Base card layout system
- Shadow + hover elevation
- Flexible content container
- Used for products, categories, deals

---

### C. Badge Component

Requirements:
- Platform badges (Amazon, Flipkart, etc.)
- Discount badges
- Rating badges

---

### D. Input Component

Requirements:
- Search input styling
- Focus state styling
- Clear button (optional)
- Responsive width handling

---

### E. Loader Component

Requirements:
- Skeleton loaders for product cards
- Spinner loader for API calls
- Must match design system styling

---

### F. Modal Component

Requirements:
- Overlay system
- Centered modal layout
- Open/close animation
- Used for filters and alerts

---

## 4. Component Reusability Rules

- Components must NOT depend on page-specific logic
- All components must accept dynamic data via:
  - data attributes OR
  - JavaScript function parameters
- Components must be usable in:
  - homepage
  - search page
  - category page
  - product page

---

## 5. JavaScript Standards

- Use modular functions only
- No global variables
- No inline event handlers
- DOM manipulation must be minimal and structured

---

## 6. Performance Rules

- Avoid unnecessary DOM re-renders
- Use document fragments where possible
- Lazy initialize heavy UI components

---

## 7. Validation Checklist

Ensure:
- All UI components follow same design system
- No hardcoded colors, spacing, or fonts
- Components are reusable across pages
- Components are responsive by default
- UI remains consistent across entire frontend
- No duplication of component logic


# Step 22 to Step 23 Instructions

---

# Step 22: Build the Homepage with Featured Products and Categories

## Objective
Create a dynamic, API-driven homepage that showcases featured products and categories using a consistent design system and reusable components.

---

## Requirements

### 1. Page Structure

Create:

frontend/pages/index.html  
frontend/pages/index.js  
frontend/pages/index.css  

---

## 2. Layout Structure (Mandatory)

Homepage must include:

- Navbar (injected via layout system)
- Hero section (search + intro)
- Categories section
- Featured products section
- Deals/highlight section (optional)
- Footer (injected via layout system)

---

## 3. API Integration

Use backend APIs:

- GET /api/categories
- GET /api/products?featured=true (or equivalent flag logic)

All API calls must be handled via:

frontend/utils/api.js

---

## 4. Hero Section

Requirements:
- Large search bar (centered)
- Tagline text (simple, minimal)
- Call-to-action button (optional navigation to products page)

---

## 5. Categories Section

Requirements:
- Fetch categories dynamically from backend
- Display as horizontal scroll or grid
- Each category card must be clickable
- Clicking redirects to filtered product listing page:
  products.html?category=<category_id>

---

## 6. Featured Products Section

Requirements:
- Display top products from backend
- Use reusable product card component
- Grid layout:
  - Desktop: 4 columns
  - Tablet: 2–3 columns
  - Mobile: 1 column

---

## 7. UI States (Mandatory)

Implement:
- Loading skeleton for categories and products
- Empty state if no data
- Error state if API fails

---

## 8. Performance Rules

- Load categories and products in parallel
- Avoid blocking rendering
- Use lazy rendering for product grid

---

## 9. Design System Enforcement

All homepage UI must strictly use:

- CSS variables (colors, spacing, typography)
- Reusable components (buttons, cards, badges)
- Consistent spacing scale
- Responsive grid system

---

## 10. Validation Checklist

Ensure:
- Homepage loads data dynamically from APIs
- Categories are clickable and functional
- Featured products render correctly
- Layout is responsive across devices
- UI follows consistent design system
- No hardcoded product or category data exists

---

# Step 23: Build a Reusable Product Card Component

## Objective
Create a fully reusable, data-driven product card component used across homepage, listing page, and search results with strict design consistency.

---

## Requirements

### 1. Component Location

Create:

frontend/components/ui/product-card/

Files:
- product-card.html
- product-card.js
- product-card.css

---

## 2. Data Input Structure

Product card must accept a JavaScript object:

{
  id: string,
  title: string,
  image: string,
  price: number,
  original_price: number,
  rating: number,
  review_count: number,
  platform: string,
  affiliate_url: string
}

---

## 3. UI Structure

Each product card must display:

- Product image (lazy loaded)
- Product title (truncated after 2 lines)
- Price section:
  - Current price
  - Original price (if exists, strikethrough)
  - Discount badge (if applicable)
- Rating section:
  - Star rating UI
  - Review count
- Platform badge (Amazon, Flipkart, etc.)
- CTA button: “View Deal”

---

## 4. Behavior Rules

- Entire card clickable OR CTA button triggers action (choose consistent approach)
- CTA must trigger backend redirect:
  /api/redirect/<product_id>
- Must open affiliate link in new tab via backend tracking

---

## 5. Styling Rules

- Must follow global design system
- Use CSS variables only
- Maintain consistent card height
- Ensure hover elevation effect
- Maintain equal spacing across all cards

---

## 6. Responsiveness Rules

- Mobile: full width cards
- Tablet: 2–3 column layout support
- Desktop: 4 column layout compatibility

---

## 7. Performance Rules

- Avoid DOM reflows during render
- Use document fragments for batch rendering
- Lazy load images

---

## 8. Reusability Rules

Product card must:
- Work in homepage
- Work in listing page
- Work in search results
- Work in recommendation sections

No page-specific logic allowed inside component.

---

## 9. Validation Checklist

Ensure:
- Product card renders from any valid product object
- UI is consistent across all pages
- Affiliate button works correctly
- No hardcoded data exists
- Component is fully reusable and isolated
- Design system consistency is strictly followed

# Step 24 to Step 26 Instructions

---

# Step 24: Build a Dynamic Product Listing Page Using Backend APIs

## Objective
Create a scalable, API-driven product listing page that dynamically renders products from backend services with filtering, sorting, and loading states.

---

## Requirements

### 1. Page Structure

Create:

frontend/pages/products.html  
frontend/pages/products.js  
frontend/pages/products.css  

---

## 2. API Integration

Use backend endpoint:

GET /api/products

Optional query params:
- category
- search
- sort
- price range (future support)

All API calls must be handled via:

frontend/utils/api.js

---

## 3. Page Layout Structure

Product listing page must include:

- Navbar (injected layout system)
- Filter sidebar (optional expandable panel)
- Search bar (reusable component)
- Sort dropdown
- Product grid container
- Footer (injected layout system)

---

## 4. Product Grid Behavior

- Render products dynamically using API response
- Use reusable Product Card component
- Maintain consistent grid system:
  - Desktop: 4 columns
  - Tablet: 2–3 columns
  - Mobile: 1 column

---

## 5. Filtering & Sorting

### Filters:
- Category filter (from /api/categories)
- Price range (UI only if backend not ready)

### Sorting:
- Price: low → high
- Price: high → low
- Rating: high → low

---

## 6. UI States (Mandatory)

Implement:
- Loading state (skeleton cards)
- Empty state (no products found)
- Error state (API failure)

---

## 7. Performance Rules

- Lazy render product cards
- Avoid full page reload on filter/sort
- Use debounced search input

---

## 8. Validation Checklist

Ensure:
- Products load dynamically from API
- Filters update product list without reload
- Sorting works correctly
- UI is responsive and consistent
- Loading and error states are handled

---

# Step 25: Build a Dynamic Product Detail Page Using Query Parameters or Dynamic Routing Logic

## Objective
Create a product detail page that dynamically loads full product information based on product ID from backend API.

---

## Requirements

### 1. Page Structure

Create:

frontend/pages/product.html  
frontend/pages/product.js  
frontend/pages/product.css  

---

## 2. Routing Logic

Since this is vanilla JS:

Use query parameter:

?product_id=<id>

Example:
product.html?product_id=12345

---

## 3. API Integration

Use backend endpoint:

GET /api/products/<product_id>

Fetch full product details dynamically.

---

## 4. Page Layout Structure

Product detail page must include:

- Navbar (layout injected)
- Product image gallery section
- Product title section
- Price section
- Rating & review summary
- Offer/discount section
- Affiliate button section
- Related products section (optional)
- Footer (layout injected)

---

## 5. Product Image Section

Requirements:
- Main large image
- Thumbnail gallery (if multiple images)
- Click-to-change main image behavior

---

## 6. Product Info Section

Display:
- Product title
- Description (short or expandable)
- Platform badge (Amazon, Flipkart, etc.)
- Rating stars
- Review count

---

## 7. Affiliate CTA Button

Requirements:
- “Buy Now” or “View Deal” button
- Must redirect through backend:

GET /api/redirect/<product_id>

- Must track click before redirect

---

## 8. UI States

Implement:
- Loading skeleton for product page
- Error state if product not found
- Fallback UI for missing fields

---

## 9. Performance Rules

- Load product data once on page load
- Avoid repeated API calls
- Cache product data in memory (optional)

---

## 10. Validation Checklist

Ensure:
- Product loads dynamically via product_id
- All product details render correctly
- Image gallery works properly
- Affiliate redirect works via backend
- Page is fully responsive

---

# Step 26: Display Product Images, Prices, Ratings, Offers, and Affiliate Buttons

## Objective
Standardize and visually optimize product data rendering across listing and detail pages using consistent UI components and design system.

---

## Requirements

### 1. Unified Product Display Rules

All product UI must display:

- Product images
- Title
- Current price
- Original price (if available)
- Discount percentage (calculated if possible)
- Rating (star-based UI)
- Review count
- Platform badge
- Affiliate CTA button

---

## 2. Pricing Display Logic

### Rules:
- If original_price > price:
  - Show strikethrough original price
  - Show discount percentage
- If no original_price:
  - Show only price

---

## 3. Rating Display

- Convert numeric rating into star UI
- Example:
  - 4.5 → 4 full stars + half star
- Show review count next to rating

---

## 4. Offer Display

- Highlight discount using badge component
- Use consistent color from design system
- Example:
  - “20% OFF” badge

---

## 5. Affiliate Button Rules

- Must use consistent button component
- Must always redirect through backend tracking endpoint
- Must open in new tab

---

## 6. Image Handling Rules

- Use lazy loading for images
- Provide fallback image if missing
- Maintain consistent aspect ratio (no distortion)

---

## 7. UI Consistency Rules

All product displays must:
- Use shared CSS variables
- Use reusable components (card, badge, button)
- Maintain consistent spacing system
- Follow grid system rules

---

## 8. Validation Checklist

Ensure:
- Product UI is identical across listing and detail pages
- Pricing logic is correct and consistent
- Ratings are visually standardized
- Affiliate buttons always route through backend
- UI is responsive and visually aligned with design system