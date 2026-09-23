import asyncio
import os
from playwright.async_api import async_playwright

BASE_URL = "http://127.0.0.1:8006"
OUTPUT_DIR = "/Users/apple/projects/rare-disease-patient-finding-agent/docs/screenshots"

async def capture_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={"width": 1440, "height": 960},
            device_scale_factor=2
        )
        page = await context.new_page()

        # 1. UC-01: Executive Dashboard & Target Compression Funnel
        print("Capturing UC-01: Executive Dashboard & Target Compression Funnel...")
        await page.goto(f"{BASE_URL}/", wait_until="networkidle")
        await page.wait_for_timeout(1500)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc01_executive_dashboard.png")

        # 2. UC-02: Territory Call Planner & Prioritized Target Table
        print("Capturing UC-02: Territory Call Planner & HCP Prioritization...")
        await page.click("#tabBtnCallPlan")
        await page.wait_for_timeout(1200)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc02_territory_call_planner.png")

        # 3. UC-03: HCP 360 Profile & TreeSHAP Waterfall Drivers
        print("Capturing UC-03: HCP 360 Profile & Explainable SHAP Attribution...")
        # Click the first "Explore 360" button in the table
        first_explore_btn = page.locator("button:has-text('Explore 360')").first
        if await first_explore_btn.is_visible():
            await first_explore_btn.click()
            await page.wait_for_timeout(1000)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc03_hcp_360_shap_waterfall.png")

        # 4. UC-04: Next Best Action (NBA) Engine & Veeva CRM Push Alert
        print("Capturing UC-04: Next Best Action & CRM Push Alerting...")
        # Scroll the drawer content down to focus the NBA & CRM card
        drawer = page.locator("#drawerContent")
        if await drawer.is_visible():
            await page.evaluate("document.getElementById('drawerContent').scrollTop = 380")
            await page.wait_for_timeout(600)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc04_next_best_action_crm_push.png")

        # Close drawer
        await page.click(".btn-close-drawer")
        await page.wait_for_timeout(400)

        # 5. UC-05: Field Rep Feedback Learning Loop
        print("Capturing UC-05: Field Rep Feedback Learning Modal...")
        # Open feedback modal via evaluate or button click
        await page.evaluate("openFeedbackModal('HCP-0001', 'Dr. Sarah Jenkins')")
        await page.wait_for_timeout(800)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc05_field_feedback_learning.png")

        # Close modal
        await page.evaluate("closeFeedbackModal()")
        await page.wait_for_timeout(400)

        # 6. UC-06: Responsible AI Governance & Compliance Audit Trail
        print("Capturing UC-06: Governance & Zero-PHI Compliance Audit Trail...")
        await page.click("#tabBtnGovernance")
        await page.wait_for_timeout(1200)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc06_compliance_audit_trail.png")

        # 7. UC-07: Real-Time Pipeline Orchestration Toast
        print("Capturing UC-07: Real-Time Pipeline Orchestration...")
        await page.click("#tabBtnDashboard")
        await page.wait_for_timeout(500)
        await page.click("#btnRunPipeline")
        await page.wait_for_timeout(1000)
        await page.screenshot(path=f"{OUTPUT_DIR}/uc07_pipeline_orchestration.png")

        await browser.close()
        print(f"All clinical/commercial use-case screenshots successfully captured to {OUTPUT_DIR}!")

if __name__ == "__main__":
    asyncio.run(capture_all())
