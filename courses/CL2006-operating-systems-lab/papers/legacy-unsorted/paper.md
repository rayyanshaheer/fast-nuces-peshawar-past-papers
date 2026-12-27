# legacy-unsorted

3. A Program has 6 * 6 Matrix. Once the program detect CTRL + C Signal it will multiply 1 to all the members of the first two rows of the Matrix and will pass rest of the Matrix to another process created using fork system call, the pipe IPC technique should be used for this communication. After receiving the Matrix the newly created process will multiply 3 to the 3rd and 4th rows of the Matrix and will pass rest of the Matrix using Shared Memory IPC technique to a new process created by another fork call, in this process the 5th and 6th rows will be multiplied by 4. Now the Matrix will be returned in the backward sequence with the same IPC techniques to the starting process from where the communication is initiated. Use any synchronization technique to ensure the communication is safe. Write a shell script to compile and execute this program and place the output in a file located at Desktop/Myname/directory/file.txt

Good Luck!
