Shopping Center Waste Analytics

A simple Python tool I built to automate the data analysis of my Business Administration capstone project (TCC), which focused on solid waste management in shopping centers.
During the project, we tested a manual process (Concierge MVP) to weigh and track waste from food courts and stores. I wrote this script to turn those manual spreadsheets into an automated sustainability report, helping identify where waste contamination happens and how much it costs.

What this script does

• Reads weighing data: Loads daily waste records from pesagem_residuos.csv.
• Tracks sorting accuracy: Calculates the total weight (kg) and the percentage of properly sorted vs. contaminated waste.
• Measures financial impact: Shows total disposal costs and isolates extra expenses caused by improper sorting.
• Flags problem areas: Lists which stores or sectors had the most sorting errors so managers know where to focus environmental training.
• Data integrity check: Generates a SHA-256 hash at the end of the exported .txt report so you can verify that the numbers haven't been altered after generation.

Files

• analisador_residuos.py — Main Python script (uses only native libraries: csv, collections, hashlib, and datetime).
• pesagem_residuos.csv — Sample dataset simulating food court and store waste logs.

How to run it

Make sure you have Python 3 installed, then run:
bash
git clone https://github.com/daniellesoftware/shopping-waste-analytics.git
cd shopping-waste-analytics
python analisador_residuos.py
Use o código com cuidado.
The summary will print in your terminal and save automatically as relatorio_sustentabilidade.txt.

Next steps

I'm starting my Bachelor's in Information Systems (BSI) at IFSP in 2027, and I plan to keep expanding this idea—especially exploring basic AI/computer vision to help classify waste automatically and improving how sensor data is protected.
Built by Danielle Costa (GitHub)
