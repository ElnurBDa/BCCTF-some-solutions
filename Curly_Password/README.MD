Task:
A modern approach to secure passwords is to use passphrases to create easy to remember and long passwords. A user used this techinque however they picked 3 words from our home page to use separated by underscores ("_"). They also thought it would be funny to wrap it in our slug. The flag is the password. eb02e84ccdc45f873c633846efa027b4726a9552a7dad42927ec627e929a500d
For example, the passsword may be BCCTF{word1_word2_word3}

- hash is SHA256

- first is to scrape the Home Page
```bash
docker run -it --rm -v "${PWD}:/host" ghcr.io/digininja/cewl https://bearcatctf.io/ > ../wordlist.lst
```

- second is to make AI generate a hash cracking program :)
```bash
python3 cracker.py
```

- Answer: `BCCTF{sponsor_cybersecurity_Innovation}`
