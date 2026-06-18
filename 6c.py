import streamlit as st
import pandas as pd
import numpy as np

st.title('fist data science project')
st.header('marks dash board')

name=st.text_input('enter ur name')
marks=st.slider('enter ur marks:',0,100,50)

if st.button('submit'):
    st.write('hello',name)
    if marks>=50:
        st.success('pass')
    else:
        st.error('fail')


data=pd.DataFrame({''
      'subjects':['mathes','english','python'],
      'marks':[85,90,75]
})
st.dataframe(data)