##  Optimizing Docker image size 
- Use a minimal base image(prefer alpine and slim image over ubuntu and debian)
- Every RUN, copy, add command creates a new layer. Minimize the number of layers by combining multiple RUN commands into one.
- Clean up the temporary files 
- Use .dockerignore 
- Use multi-stage build. Use builder image to generate files and use those files in the production image. 



