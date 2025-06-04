## All environment are not same 
Output of Software code depends on many thing 
- Which operating system is it running on ?
- Which processor is it using (e.g. x-86, amd) ?
- which version of runtime/compiler (python, java, c++ compiler) is it using (python2 vs python3) ?
- lightweight and fast startup 
- easier CI and CD 


Because software engineers have different kinds of machines. Same code can give different output/performance depending upon the system. To ensure the consistency between different machines, we need a way to isolate the runtime environment. so that it become reproducible on a separate machine.
