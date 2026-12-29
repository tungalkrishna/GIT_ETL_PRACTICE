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




scd_type_2_validation(sdf)

