## 🔍 Walkthrough

1. **Analyzing the Application**  
   - Start by exploring the web application and interacting with the available routes (`/`, `/hummingbird`, `/peacock`, `/eagle`).  
   - Pay attention to the images displayed on each page. The footer comments in the HTML templates hint at hidden data:  
     `<!-- Do all the images reveal everything at first glance? -->`.  
   - Download the images (`hummingbird.jpeg`, `peacock.jpeg`, `eagle.jpeg`) for further analysis.

2. **Steganographic Analysis with Steghide**  
   - Use **Steghide**, a command-line tool, to extract hidden data from the images.  

   - Start with the `hummingbird.jpeg` image:  
     ```bash
     steghide extract -sf hummingbird.jpeg
     ```   
     - This will extract the first part of the flag: `FLAGPART1` (`CTF{s1l3nc3`).  
     - The hint in `FLAGPART1.txt`—*"What follows may stay hidden... unless you remember where this began."*—suggests using this part as the passphrase for the next step.

   - Use `FLAGPART1` as the passphrase to extract the second part of the flag from `peacock.jpeg`:  
     ```bash
     steghide extract -sf peacock.jpeg -p "CTF{s1l3nc3"
     ```  
     - This will extract the second part of the flag: `FLAGPART2` (`_b3tw33n_th`).  

   - Use `FLAGPART2` as the passphrase to extract the third part of the flag from `eagle.jpeg`:  
     ```bash
     steghide extract -sf eagle.jpeg -p "_b3tw33n_th"
     ```  
     - This will extract the third part of the flag: `FLAGPART3` (`3_f34th3rs}`).  

3. **Combining Results**  
   - Combine the extracted parts of the flag from all three images:  
   - The final flag will be in the format: `CTF{s1l3nc3_b3tw33n_th3_f34th3rs}`.