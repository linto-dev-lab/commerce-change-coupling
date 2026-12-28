from measure import area

CASES = {
    "saleor/discount/utils.py": "promotion",
    "saleor/graphql/order/mutations/x.py": "order",
    "saleor/warehouse/models.py": "warehouse",
    "saleor/order/tests/test_x.py": None,
    "app/code/Magento/SalesRule/Model/Rule.php": "promotion",
    "app/code/Magento/CatalogInventory/Model/Stock.php": "warehouse",
    "app/code/Magento/CatalogRule/Model/Rule.php": "promotion",
    "app/code/Magento/Sales/Model/Order.php": "order",
    "app/code/Magento/Catalog/Model/Product.php": "catalog",
    "src/Core/Checkout/Promotion/Cart/PromotionProcessor.php": "promotion",
    "src/Core/Checkout/Promotion/PromotionEntity.php": "promotion",
    "src/Core/Content/Product/Stock/StockStorage.php": "warehouse",
    "src/Core/Content/Rule/RuleEntity.php": None,
    "packages/modules/stock-location/src/index.ts": "warehouse",
    "packages/Webkul/CartRule/src/Helpers/CartRule.php": "promotion",
    "README.md": None,
}
for path, want in CASES.items():
    assert area(path) == want, (path, area(path), want)
print("ok", len(CASES))
