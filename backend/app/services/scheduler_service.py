import logging
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from app.services import affiliate_integration
from app.utils import parser

logger = logging.getLogger(__name__)

AFFILIATE_SOURCES = ['amazon', 'flipkart', 'aliexpress', 'meesho']
DEFAULT_INTERVAL_HOURS = 6

scheduler = None

def run_affiliate_update_job():
    """Fetch, parse, and store affiliate products from all sources."""
    logger.info(f"Starting affiliate update job at {datetime.utcnow()}")
    
    for source in AFFILIATE_SOURCES:
        try:
            logger.info(f"Fetching products from {source}")
            
            raw_products = affiliate_integration.fetch_affiliate_products(source)
            
            if not raw_products:
                logger.warning(f"No products fetched from {source}")
                continue
            
            normalized_products = []
            for raw_product in raw_products:
                parsed = parser.parse_affiliate_product(raw_product, source)
                if parsed:
                    normalized_products.append(parsed)
            
            if not normalized_products:
                logger.warning(f"No products parsed from {source}")
                continue
            
            from app.services.affiliate_service import store_normalized_products
            result = store_normalized_products(normalized_products)
            
            logger.info(f"Source {source}: inserted={result.get('inserted', 0)}, "
                       f"updated={result.get('updated', 0)}, failed={result.get('failed', 0)}")
            
        except Exception as e:
            logger.error(f"Error processing {source}: {str(e)}")
            continue
    
    logger.info(f"Affiliate update job completed at {datetime.utcnow()}")

def start_scheduler():
    """Start the APScheduler background scheduler."""
    global scheduler
    
    if scheduler is not None and scheduler.running:
        logger.warning("Scheduler already running")
        return
    
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        run_affiliate_update_job,
        trigger=IntervalTrigger(hours=DEFAULT_INTERVAL_HOURS),
        id='affiliate_update_job',
        name='Affiliate Product Update',
        replace_existing=True
    )
    
    scheduler.start()
    logger.info(f"Scheduler started with {DEFAULT_INTERVAL_HOURS} hour interval")
    
    run_affiliate_update_job()

def stop_scheduler():
    """Stop the scheduler."""
    global scheduler
    
    if scheduler is not None and scheduler.running:
        scheduler.shutdown()
        scheduler = None
        logger.info("Scheduler stopped")

def get_scheduler_status():
    """Get scheduler status."""
    if scheduler is None or not scheduler.running:
        return {'running': False}
    
    jobs = scheduler.get_jobs()
    return {
        'running': True,
        'interval_hours': DEFAULT_INTERVAL_HOURS,
        'jobs': [{'id': j.id, 'name': j.name} for j in jobs]
    }