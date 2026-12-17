# demo/: fictional sample data

Everything in this folder is made up (people, clients, projects, meetings). It exists so reviewers can see the dashboard working before real data is ingested. Open `demo/index.html`.

Agents: never treat demo/ as lab knowledge, never copy from it into wiki/, and never answer questions from it. Rebuild with:

    python dashboard/build.py --wiki demo/wiki --out demo

Delete this folder once the real wiki has enough content.
