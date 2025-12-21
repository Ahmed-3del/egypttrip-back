#!/bin/bash
# Test script for assigning tags to service items

echo "======================================"
echo "Testing Tag Assignment to Service Item"
echo "======================================"
echo ""

# Get current service item state
echo "1. Current service item (before):"
curl -X GET "http://localhost:8000/api/services/items/tastd/" 2>/dev/null | python -m json.tool | grep -A10 '"tags"' | head -15
echo ""
echo ""

# Assign tag (requires admin authentication)
echo "2. Assigning tag ID 1 to service item..."
echo "   Note: This requires admin authentication"
echo "   Command: PATCH /api/services/items/tastd/"
echo "   Body: {\"tag_ids\": [1]}"
echo ""
echo "   For testing with admin token:"
echo "   curl -X PATCH 'http://localhost:8000/api/services/items/tastd/' \\"
echo "        -H 'Content-Type: application/json' \\"
echo "        -H 'Authorization: Token YOUR_ADMIN_TOKEN' \\"
echo "        -d '{\"tag_ids\": [1]}'"
echo ""

# Alternative: Using Django shell
echo "3. Alternative - Using Django shell (auto-run):"
echo "   Running: python manage.py shell..."
cd /home/ahmed-ewies/ahmed/work/egypttrip-back
source venv/bin/activate

python manage.py shell << 'PYTHON_SCRIPT'
from services.models import ServiceItem, Tag

# Get the service item and tag
item = ServiceItem.objects.get(id=1)
tag = Tag.objects.get(id=1)

print(f"\nBefore: Service item '{item.title}' has {item.tags.count()} tags")
print(f"Tags: {[t.name for t in item.tags.all()]}")

# Add the tag
item.tags.add(tag)
print(f"\nAdding tag '{tag.name}'...")

print(f"\nAfter: Service item '{item.title}' has {item.tags.count()} tags")
print(f"Tags: {[t.name for t in item.tags.all()]}")
PYTHON_SCRIPT

echo ""
echo "4. Verifying via API (after):"
curl -X GET "http://localhost:8000/api/services/items/tastd/" 2>/dev/null | python -m json.tool | grep -A15 '"tags"'
echo ""
echo ""
echo "======================================"
echo "✅ Test Complete!"
echo "======================================"
