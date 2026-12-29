import pandas as pd

source_data=pd.read_csv(r"C:\Users\krishna\Downloads\DIM_CUSTOMERS_SCD2.csv")

sdf=pd.DataFrame(source_data)

print(sdf.columns)

def scd_type_2_validation(sdf):

    print("\nsurrogate key validation")
    duplicate=sdf.groupby("CUSTOMER_KEY").size()

    duplicate=duplicate[duplicate>1]

    if len(duplicate)==0:
        print("No dupliacte surrogate key : validation pass")

    else :
        print("surrogate key Validation : FAIL")

    print("\nONLY ONE ACTIVE RECORD VALIDATION")

    result1=sdf[sdf["END_DATE"].isnull()].groupby("CUSTOMER_ID").size()
    result1=result1[result1>1]

    if len(result1) == 0:
        print("Only one Active record per Customer : validation pass\n")

    else:
        print("Only one Active record per Customer : FAIL")
        print(result1)


    print("\nstart date < end_data validation")

    # Convert object/string columns into datetime
    sdf["START_DATE"] = pd.to_datetime(
        sdf["START_DATE"], format="%d-%m-%Y", errors="coerce"
    )

    sdf["END_DATE"] = pd.to_datetime(
        sdf["END_DATE"], format="%d-%m-%Y", errors="coerce"
    )

    # print(sdf["START_DATE"].dtype)

    date_validation = sdf[sdf["END_DATE"].notna() & (sdf["END_DATE"]<sdf["START_DATE"])]

    if len(date_validation)==0:
        print("Start_date < End date : Validation PASS")

    else:
        print("Start_date < End date : Validation FAILED")
        print(date_validation.to_string())




import pandas as pd

source_data = pd.read_csv(
    r"C:\Users\krishna\Downloads\DIM_CUSTOMERS_SCD1.csv"
)

sdf = pd.DataFrame(source_data)


def scd_type_one_validation(sdf):

    print("\n===== SCD TYPE 1 VALIDATION =====")

    # 1. Surrogate key validation
    print("\n1. SURROGATE KEY VALIDATION")

    duplicate = sdf.groupby("CUSTOMER_KEY").size()

    duplicate = duplicate[duplicate > 1]

    if len(duplicate) == 0:
        print("No duplicate surrogate key: Validation PASS")

    else:
        print("Surrogate key validation: FAIL")
        print(duplicate)

    # 2. Customer ID validation
    print("\n2. CUSTOMER ID VALIDATION")

    duplicate_customer = sdf.groupby("CUSTOMER_ID").size()

    duplicate_customer = duplicate_customer[
        duplicate_customer > 1
    ]

    if len(duplicate_customer) == 0:
        print("One record per customer: Validation PASS")

    else:
        print("Customer ID validation: FAIL")
        print(duplicate_customer)

    # 3. NULL validation
    print("\n3. NULL VALIDATION")

    null_validation = sdf[
        sdf[["CUSTOMER_KEY", "CUSTOMER_ID"]].isnull().any(axis=1)
    ]

    if len(null_validation) == 0:
        print("No NULL values in mandatory columns: PASS")

    else:
        print("NULL validation: FAIL")
        print(null_validation.to_string(index=False))

    # 4. Duplicate record validation
    print("\n4. DUPLICATE RECORD VALIDATION")

    duplicate_records = sdf[
        sdf.duplicated(keep=False)
    ]

    if len(duplicate_records) == 0:
        print("No duplicate records: Validation PASS")

    else:
        print("Duplicate record validation: FAIL")
        print(duplicate_records.to_string(index=False))

    print("\n===== VALIDATION COMPLETED =====")


scd_type_one_validation(sdf)


scd_type_2_validation(sdf)



