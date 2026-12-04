# Introduction to Docker Notes

Docker is a _containerization software_ that allows us to isolate software in a similar way to virtual machines but in a much leaner way.

A Docker image is a _snapshot_ of a container that we can define to run our software, or in this case our data pipelines. By exporting our Docker images to Cloud providers such as Amazon Web Services or Google Cloud Platform we can run our containers there.

An image is kinda like the blueprint of what you need to run the container, and perform operations for that image separately. For example, in class we needed to run Azure Data Studio on Mac, which doesn't cover it since its is microsoft application. So you had to run a docker image to use that container and finally have access to azure data studio to study SQL for your DB class.

Containers are stateless --> you can run a container, but when you exit it, you lose all progress of what you downloaded
For example, we downloaded python, exited the docker container, and then re-ran the container again
When we checked the python version, it says 'python3: command not found' --> this proves

docker image: contains an entire snapshot of the entire operating system.
docker container: when we do 'docker run', we create a container from the image, and it shows what is described in the image.

so, when you exit a container, you are starting back from square 1.

## Syntax

docker run -it python:3.13.11-slim
|image name|:|tag| = together they form a docker image

docker run -it --entrypoint=bash python:3.13.11-slim --> 'entrypoint=bash' overrides python so it shows
the bash shell instead of python interpreter

## Container management

docker ps -a --> shows the history log of all containers you have
docker ps -aq --> shows a list of all containers u have on file
docker rm `docker ps -aq` --> removes all the containers

## Volume mapping 
Use a -v to directly link ur mac to the docker container!
Preethis-MBP:de-zoomcamp preethisridhar$ mkdir test
Preethis-MBP:de-zoomcamp preethisridhar$ cd test
Preethis-MBP:test preethisridhar$ ls
Preethis-MBP:test preethisridhar$ touch file1.txt file2.txt file3.txt
Preethis-MBP:test preethisridhar$ echo "Hello from host" > file1.txt
Preethis-MBP:test preethisridhar$ ls
file1.txt       file2.txt       file3.txt
Preethis-MBP:test preethisridhar$ cat file1.txt
Hello from host
Preethis-MBP:test preethisridhar$ cat file2.txt
Preethis-MBP:test preethisridhar$ cat file3.txt
Preethis-MBP:test preethisridhar$ cat file1.txt
Hello from host
Preethis-MBP:test preethisridhar$ ls
file1.txt       file2.txt       file3.txt       script.py
Preethis-MBP:test preethisridhar$ python script.py 
bash: python: command not found
Preethis-MBP:test preethisridhar$ python3 script.py 
Preethis-MBP:test preethisridhar$ python3 script.py 
Files in /Users/preethisridhar/Desktop/de-zoomcamp/test:
  - file2.txt
    Content: 
  - file3.txt
    Content: 
  - file1.txt
    Content: Hello from host

Preethis-MBP:test preethisridhar$ cd ..
Preethis-MBP:de-zoomcamp preethisridhar$ ls
README.md       test
Preethis-MBP:de-zoomcamp preethisridhar$ pwd
/Users/preethisridhar/Desktop/de-zoomcamp
Preethis-MBP:de-zoomcamp preethisridhar$ echo $(pwd)/test
/Users/preethisridhar/Desktop/de-zoomcamp/test
Preethis-MBP:de-zoomcamp preethisridhar$ docker run -it --entrypoint=bash -v $(pwd)/test:/app/test python:3.13.11-slim
root@5d1d267b508f:/# ls
app  bin  boot  dev  etc  home  lib  lib64  media  mnt  opt  proc  root  run  sbin  srv  sys  tmp  usr  var
root@5d1d267b508f:/# cd app
root@5d1d267b508f:/app# ls
test
root@5d1d267b508f:/app# cd test
root@5d1d267b508f:/app/test# ls
file1.txt  file2.txt  file3.txt  script.py
root@5d1d267b508f:/app/test# python script.py 
Files in /app/test:
  - file2.txt
    Content: 
  - file3.txt
    Content: 
  - file1.txt
    Content: Hello from host

root@5d1d267b508f:/app/test# 

# Virtual Environments and Data Pipelines
A pipeline is a service that takes in input from a source (CSV) and produces an output.
Ex. Take the NYC taxi data -> process the data -> will be processed into a database or warehouse.
