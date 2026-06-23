import streamlit as st
from factorial import fact

def main():
    st.title("Factorial Calculator") #tiêu đề của web app
    number = st.number_input("Enter a number:", min_value = 0, max_value = 900) #nhập số nguyên từ 0 đến 900 để tính giai thừa

    if st.button("Calculate"):
        result = fact(number) #đi vào factorial.py để tính giai thừa của số đã nhập
        st.write(f"The factorial of {number} is {result}") #in ra kết quả tính giai thừa của số đã nhập
        st.toast("Done", icon="✅")
        st.snow() # hiệu ứng sau khi tính toán xong

if __name__ == "__main__": 
    main()