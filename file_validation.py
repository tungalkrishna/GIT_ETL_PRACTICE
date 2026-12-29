import pandas as pd




file_path_file=pd.read_excel(io=r"C:\Users\krishna\OneDrive\Desktop\config_file_path.xlsx")
# print(file_path_file.shape[0])

df=pd.DataFrame(file_path_file)
print(df.shape[0])
print(file_path_file.to_string())


def read_file(file_path):

    df=None

    if file_path.endswith(".csv"):
        df=pd.read_csv(file_path)


    elif file_path.endswith(".json"):
        df=pd.read_json(file_path)

    elif file_path.endswith(".xlsx"):
        df=pd.read_excel(file_path)

    elif file_path.endswith(".parquet"):
        df=pd.read_parquet(file_path)

    else:
        print("Invalid file format")

    return df


def record_count(source_df,target_df):
    count_src_df=source_df.shape[0]
    count_target_df=target_df.shape[0]

    if count_src_df==count_target_df:

        print("record count validation pass")
    else :
        print("record count validation Failed")


def duplicate_check(df_target,key):

   duplicate_records=df_target[df_target.duplicated(subset=[key],keep=False)]
   if duplicate_records.empty:
       print("Duplicate validation Passed")


   else:
       print("Duplicate validation Failes : There is  duplicates")
       print(duplicate_records)

def Null_validation(df,key_colums):

    key_colums=[col for col in key_colums.split(",")]
    count=0
    for col in key_colums:
        null_count=df[col].isnull().sum()

        blank_count = (
            df[col].astype("string").str.strip().eq("").sum()
        )

        total = null_count + blank_count
        count += total

        if null_count==0 & blank_count==0:
            continue
        else:
            print(f"{col} has NULL: {null_count} and BLANK :{blank_count}")


        # print(count)

    if count==0:
        print("Null Validation PASS")
    else:
        print("Null validation FAILED")
        print(f"Null count is {count}")

for row in df.itertuples():
    source_path=row.source_path
    target_path=row.target_path
    key=row.key
    mandatory_colums=row.mandatory_colums


    print(source_path)

    print(read_file(source_path))
    print(read_file(target_path))

    source_df=read_file(source_path)
    target_df=read_file(target_path)

    # print(target_df.colums)

    # record_count(source_df, target_df)
    #
    # duplicate_check(df_target=target_df,key= key)

    Null_validation(target_df, mandatory_colums)







