#* ---------- stage : 1 ----------
#* set up base image as builder
FROM python:3.12-slim AS builder

#* set up working directory
WORKDIR /working_dir

#* stop .pyc cache files and show real logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

#* copy requirements.txt in working_dir
COPY requirements.txt .

#* install all requirements in store_in_me directory
RUN pip install --no-cache-dir --prefix=/store_in_me -r requirements.txt


#* ---------- stage : 2 ----------
#* set up base image
FROM python:3.12-slim 

#* set up working directory
WORKDIR /actual_dir

#* stop .pyc cache files and show real logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

#* set non root user 
RUN useradd --create-home i_am_non_root_user

#* copy all requirements from store_in_me directory
COPY --from=builder /store_in_me /usr/local

#* create a log folder and give it ownership to non root user (i_am_non_root_user)
RUN mkdir -p /actual_dir/logs && chown -R i_am_non_root_user:i_am_non_root_user /actual_dir/logs

#* copy files with user ownership
COPY --chown=i_am_non_root_user:i_am_non_root_user . .

#* switch to non root user (i_am_non_root_user)
USER i_am_non_root_user

#* set up container por
EXPOSE 8000

#* run container
CMD [ "uvicorn", "app.main:wrong_app", "--host", "0.0.0.0", "--port", "8000" ]
