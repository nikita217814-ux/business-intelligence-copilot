CREATE TABLE IF NOT EXISTS clean_transactions (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    UnitPrice DECIMAL(10, 2),
    CustomerID INT,
    Country VARCHAR(50),
    Revenue DECIMAL(10, 2)
);

CREATE INDEX idx_date ON clean_transactions(InvoiceDate);
CREATE INDEX idx_customer ON clean_transactions(CustomerID);
CREATE INDEX idx_stock ON clean_transactions(StockCode);