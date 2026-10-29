# base image
FROM python:3.13

# set working directory
WORKDIR /main

# install dependencies
COPY requirement.txt .


# run
RUN pip install --no-cache-dir -r requirement.txt
COPY . .
# expose port
EXPOSE 8000 8501

# cmd
CMD ["streamlit", "run", "main.py"]