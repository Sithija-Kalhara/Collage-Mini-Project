-- Banking & Finance | Japanese Edition | SQL Practice Database
-- Portable schema/data for SQLite and MySQL 8+ (explicit IDs and foreign keys).
-- Contains fictional sample records for learning.

CREATE TABLE Customers (
    CustomerID INTEGER PRIMARY KEY,
    CustomerName VARCHAR(80) NOT NULL,
    City VARCHAR(60) NOT NULL,
    Age INTEGER NOT NULL
);

CREATE TABLE Branches (
    BranchID INTEGER PRIMARY KEY,
    BranchName VARCHAR(100) NOT NULL
);

CREATE TABLE Accounts (
    AccountID INTEGER PRIMARY KEY,
    AccountName VARCHAR(100) NOT NULL,
    BranchID INTEGER NOT NULL,
    OpeningBalance DECIMAL(12,2) NOT NULL,
    CustomerID INTEGER NOT NULL,
    FOREIGN KEY (BranchID) REFERENCES Branches(BranchID),
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

CREATE TABLE Transactions (
    TransactionID INTEGER PRIMARY KEY,
    CustomerID INTEGER NOT NULL,
    AccountID INTEGER NOT NULL,
    TransactionDate DATE NOT NULL,
    TransactionAmount DECIMAL(12,2) NOT NULL,
    Status VARCHAR(20) NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID),
    FOREIGN KEY (AccountID) REFERENCES Accounts(AccountID)
);

CREATE TABLE TransactionAudits (
    AuditID INTEGER PRIMARY KEY,
    TransactionID INTEGER NOT NULL,
    RiskScore DECIMAL(12,2) NOT NULL,
    ReviewNote VARCHAR(120) NOT NULL,
    FOREIGN KEY (TransactionID) REFERENCES Transactions(TransactionID)
);

INSERT INTO Customers (CustomerID, CustomerName, City, Age) VALUES
  (1, 'Kenta Sato', 'Tokyo', 24),
  (2, 'Misaki Suzuki', 'Osaka', 32),
  (3, 'Shota Takahashi', 'Kyoto', 27),
  (4, 'Yuko Tanaka', 'Yokohama', 41),
  (5, 'Daisuke Ito', 'Nagoya', 36),
  (6, 'Sakura Watanabe', 'Utsunomiya', 29),
  (7, 'Keiko Yamamoto', 'Sapporo', 45),
  (8, 'Yuto Nakamura', 'Fukuoka', 22);

INSERT INTO Branches (BranchID, BranchName) VALUES
  (1, 'Tokyo Central Branch'),
  (2, 'Osaka Branch'),
  (3, 'Utsunomiya Branch'),
  (4, 'Yokohama Branch');

INSERT INTO Accounts (AccountID, AccountName, BranchID, OpeningBalance, CustomerID) VALUES
  (1, 'Kenta Savings', 1, 25000, 1),
  (2, 'Misaki Current', 1, 70000, 2),
  (3, 'Shota Savings', 2, 18000, 3),
  (4, 'Yuko Salary', 2, 42000, 4),
  (5, 'Daisuke Business', 3, 85000, 5),
  (6, 'Sakura Savings', 3, 12500, 6),
  (7, 'Dormant Account', 4, 5000, 7);

INSERT INTO Transactions (TransactionID, CustomerID, AccountID, TransactionDate, TransactionAmount, Status) VALUES
  (1, 1, 1, '2025-01-08', 2500, 'Completed'),
  (2, 2, 2, '2025-01-11', 8000, 'Completed'),
  (3, 3, 3, '2025-01-15', 5000, 'Pending'),
  (4, 2, 2, '2025-02-02', 1200, 'Completed'),
  (5, 4, 4, '2025-02-07', 3000, 'Cancelled'),
  (6, 5, 5, '2025-02-16', 9500, 'Completed'),
  (7, 1, 1, '2025-03-02', 4000, 'Completed'),
  (8, 6, 6, '2025-03-05', 1150, 'Pending'),
  (9, 2, 2, '2025-03-10', 6200, 'Completed'),
  (10, 3, 3, '2025-03-14', 750, 'Completed'),
  (11, 4, 4, '2025-04-01', 2200, 'Completed'),
  (12, 5, 5, '2025-04-12', 16500, 'Pending'),
  (13, 6, 6, '2025-04-19', 3300, 'Completed'),
  (14, 3, 3, '2025-05-05', 8700, 'Completed'),
  (15, 1, 1, '2025-05-16', 1800, 'Cancelled'),
  (16, 6, 6, '2025-05-27', 4100, 'Completed'),
  (17, 4, 4, '2025-06-03', 1200, 'Completed'),
  (18, 2, 2, '2025-06-11', 2400, 'Pending');

INSERT INTO TransactionAudits (AuditID, TransactionID, RiskScore, ReviewNote) VALUES
  (1, 1, 5, 'Routine'),
  (2, 2, 12, 'Reviewed'),
  (3, 3, 23, 'Pending check'),
  (4, 4, 8, 'Verified'),
  (5, 5, 4, 'Low risk'),
  (6, 7, 30, 'Manual review'),
  (7, 9, 11, 'Clear'),
  (8, 11, 9, 'Approved'),
  (9, 13, 14, 'Monitored'),
  (10, 17, 6, 'Settled');

