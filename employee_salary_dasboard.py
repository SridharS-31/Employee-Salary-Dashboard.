import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Employee Salary Dasboard")

df = pd.read_csv("employees.csv")
df.columns = df.columns.str.strip()

st.subheader("Dataset Preview")
st.dataframe(df)
    
st.subheader("Summaery Statistics")
st.write(df.describe())

st.subheader("Key Metrics")
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Employees",df.shape[0])
    
with col2:
    avg_salary = int(df['Salary'].mean())
    st.metric("average Salary", f"${avg_salary}")
        
st.subheader("Salary filter")
min_val = int(df["Salary"].min())
max_val = int(df["Salary"].max())
min_salary = st.slider("select minimum Salary", min_val ,max_val, min_val)
    
    
filtered_df = df[df["Salary"] >=min_salary]
st.write(filtered_df)
    
st.subheader("Age vs Salary(line chart)")
fig1, ax1 = plt.subplots()
ax1.plot(filtered_df["Age"],filtered_df["Salary"], marker='o',color='green')
    
ax1.set_xlabel("Age")
ax1.set_ylabel("Salary")
ax1.grid(True)

st.pyplot(fig1)
    
st.subheader("employee Salary comparision (bar chart)")
fig2,ax2 = plt.subplots()
ax2.bar(filtered_df["Name"],filtered_df["Salary"],color='orange')
ax2.set_xlabel("Employee Name")

ax2.set_ylabel("Salary")

plt.xticks(rotation=360)
    
st.pyplot(fig2)
    
    