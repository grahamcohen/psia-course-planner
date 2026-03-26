#!/usr/bin/env python3
"""Build PSIA course planner data from curriculum."""
import json

OUTPUT = "/Users/grahamcohen/Documents/2026/Other stuff.../Sciences Po Course Planner Website/courses.json"

def C(n, p, **kw):
    c = {"name": n, "professor": p}
    c.update(kw)
    return c

d = {"year": "2024-2025",
"requirements": {"regular": {"coreCourses": 7, "concentrationCourses": 3, "quantSkills": 1, "grandOral": True, "hlm": True, "totalECTS": 120, "minValidated": 11},
"dualDegree": {"coreCourses": 5, "concentrationCourses": 3, "quantSkills": 1, "totalECTS": 60, "minValidated": 7}},
"programs": [],
"concentrations": {"regional": ["African Studies","Asian Studies","European Studies","The Americas","Middle Eastern Studies"],
"thematic": ["Agriculture and Food","Diplomacy","Environment and Sustainability","Gender Studies","Global Economy","Global Health","Global Risks","Human Rights","Intelligence Studies","Methods","Media and Writing","Migration","Project Management"]}}

# ISEC
d["programs"].append({"id":"security","name":"International Security","shortName":"ISEC","color":"#c0392b","scientificAdvisor":"Camille Grand",
"blocks":[
{"id":"sec-b1","name":"Defense and Security Economics","num":1,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Defense Economics","Edward Christie, Cind Du Bois, Caroline Buts",lecture=True),C("Economics of Conflict","Mathieu Couttenier, Jean-François Maystadt",lecture=True),C("The Defense Market","Renaud Bellais, Antonio Calcara"),C("Theoretical and Experimental Approaches to Bargaining and Conflict","Santiago Sanchez-Pages")]},
{"id":"sec-b2a","name":"War and Crises","num":"2A","semester":"Fall","year":1,"rule":"pick1from2Aor2B","courses":[
C("Understanding The Use of Force in World Politics","Ronald Hatto",lecture=True),C("Military Power in Today's World","William Hogan"),C("Strategy and Foresight","Christophe Gué et al."),C("Cybersecurity: Operational Challenges","Matthieu Barthe, Adrien Gevaudan"),C("Climate Change & International Security","Angélique Palle"),C("First Strategic Lessons of the Russian War in Ukraine","Camille Grand"),C("Exercer l'autorité: diriger et inspirer","Patrick Collet",language="fr")]},
{"id":"sec-b2b","name":"Peace and Security","num":"2B","semester":"Fall","year":1,"rule":"pick1from2Aor2B","courses":[
C("Advanced Introduction to IR & Foreign Policy Analysis","Hugo Meijer",lecture=True),C("Securitization Theory","Camilla Pagani"),C("Introduction to Critical Security Studies","Xavier Guillaume"),C("Issues in Contemporary Conflict","Ilana Bet-El"),C("European Security and Defence Policy","Luigi Lonardo, Antonio Missiroli"),C("Coopération internationale en Afrique","Maxime Roth",language="fr")]},
{"id":"sec-b3","name":"International Law and Security","num":3,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Law of Armed Conflict","Etienne Gouin, Camille Peron"),C("Legal Metamorphosis of War","Delphine Dogot"),C("Law and (In)Security in the Pre-Crime Era","Anna-Maria Getos Kalac"),C("Extraterritoriality and International Sanctions","Ardavan Amir-Aslani"),C("Outer Space Law, Security & Diplomacy","Scott Millwood"),C("Justice pénale internationale","Isabelle Fouchard, Isabelle Moulier",language="fr"),C("Justice transitionnelle","Sandrine Lefranc",language="fr"),C("The Ethics of War","Ariel Colonomos")]},
{"id":"sec-b4a","name":"Conflicts and Criminal Justice","num":"4A","semester":"Spring","year":1,"rule":"pick1from4Aor4B","courses":[
C("War Studies","Julien Theron"),C("The Use of Military Force","Michel Yakovleff"),C("Génocides et violences extrêmes","Jacques Semelin",language="fr"),C("Hybrid Threats","Nicolas de Pedro, Alejandro Romero"),C("Confronting a Crisis","David Chuter et al."),C("From War to Peace- And State-Building","Judith Gardner")]},
{"id":"sec-b4b","name":"Global Security and Diplomacy","num":"4B","semester":"Spring","year":1,"rule":"pick1from4Aor4B","courses":[
C("From Peacekeeping to Peacebuilding","Ronald Hatto"),C("Tyrrhenia NATO Exercise","Michel Yakovleff"),C("Environment, Energy and Security","Angélique Palle, Florian Opillard"),C("Human Security","Shahrbanou Tadjbakhsh"),C("Gestion des crises sécuritaires en Afrique","Emmanuel Antoine",language="fr")]},
{"id":"sec-b5a","name":"War and Crises Advanced","num":"5A","semester":"Spring","year":2,"rule":"pick1from5Aor5B","courses":[
C("Normandy Staff Ride","Patrick Collet, Steven Shultz"),C("Understanding Today's Security Challenges","Emmanuel de Dinechin, Laurent Bansept"),C("Exercice 'Coalition' à l'école de Guerre","Michel Yakovleff",language="fr"),C("How to End a War","Michel Yakovleff"),C("Navigating the Futures: Foresight","Mélissa Levaillant, Antoine Maire")]},
{"id":"sec-b5b","name":"Peace and Security Advanced","num":"5B","semester":"Spring","year":2,"rule":"pick1from5Aor5B","courses":[
C("Humanitarian Diplomacy and Negotiation","Alain Lempereur, Michele Pekar"),C("Peace Mediation and Conflict Resolution","Charles Tenenbaum"),C("Disarmament and Arms Control Law","Stuart Maslen")]},
{"id":"sec-b6a","name":"Conflicts and Criminal Justice Advanced","num":"6A","semester":"Spring","year":2,"rule":"pick1from6Aor6B","courses":[
C("War! Perceptions and Politics of Conflict Reporting","Thomas Lansner"),C("Terrorists, Kingpins and Cybercriminals","Christina Schori Liang"),C("Understanding and Responding to Violent Extremism","Shahrbanou Tadjbakhsh"),C("Victims Rights and Transitional Justice","Rana Kharouf")]},
{"id":"sec-b6b","name":"Global Security and Diplomacy Advanced","num":"6B","semester":"Spring","year":2,"rule":"pick1from6Aor6B","courses":[
C("Simulation Workshop: Iranian Nuclear Issue","Clément Therme"),C("WMD Counter-Proliferation","Fouad El Khatib"),C("Principles of Wartime Diplomacy","Dmytro Kuleba")]}
]})

# MIGD
d["programs"].append({"id":"governance","name":"International Governance and Diplomacy","shortName":"MIGD","color":"#2c3e50","scientificAdvisor":"Thierry Balzacq",
"blocks":[
{"id":"igd-b1","name":"Policy Analysis for International Governance I","num":1,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Thinking Like a Policy-Maker","Alvaro Artigas Pereira"),C("International Comparative Introduction to Policy Making","Ignasi Guardans",lecture=True),C("Policy Analysis for Global Governance","Richard Balme"),C("Analysis of EU Foreign Policy","Tom Delreux"),C("Designing and Delivering Foreign Policy","Benjamin Saoul"),C("Confronting Public Policy to Complexity","Alvaro Artigas Pereira")]},
{"id":"igd-b2","name":"International Political Economy","num":2,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Global Economics Governance","Jérôme Sgard",lecture=True),C("Global Financial Regulation","Howard Davies",lecture=True),C("Economics and Globalization","Giorgio Barba Navaretti",lecture=True),C("International Political Economy","Jean-Pierre Landau",lecture=True),C("International Trade: Theory, Implications and Policy","Michael Blanga-Gubbay")]},
{"id":"igd-b3","name":"International Organizations and Fundamentals of Diplomacy","num":3,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Carrots and Sticks","Staffan de Mistura",lecture=True),C("Diplomatic Practices in the World","Christian Lequesne"),C("Introduction to Science Diplomacy","Stéphanie Balme"),C("Analyse de la politique étrangère","Frédéric Ramel",language="fr"),C("Cultural Diplomacy","Pierre Buhler"),C("Grand Strategy in Diplomacy Past and Present","Bruno Stagno Ugarte",lecture=True),C("Today's Public Diplomacy","Odette Tomescu-Hatto"),C("Fundamentals of Economic Diplomacy","Victor Luiz do Prado, Howard Davies, Paolo Guerrieri"),C("Introduction to Contemporary Geopolitics","Vuk Jeremic"),C("Advanced Introduction to IR & Foreign Policy Analysis","Hugo Meijer"),C("Populism and the Crisis of Democracy","Yascha Mounk")]},
{"id":"igd-b4","name":"Policy Analysis for International Governance II","num":4,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Public Policy: Strategy, Implementation and Evaluation","Nicolas Tenzer"),C("Emerging Economies and Development Strategies","Alvaro Artigas Pereira"),C("Social Protection Systems in the Western World","Nathalie Morel"),C("Nuclear Weapons Policy in International Relations","Clara Portela"),C("Global Governance: Overcoming Fragmentation","Olivier de Schutter"),C("Enhancing Human Capital","Fabrice Henard"),C("Policy Challenges in Governing Digital Technologies","Julien Nocetti"),C("Health Systems Strengthening and Global Health","Guillaume Dedet"),C("Governing the Digital Economy","Beatriz Kira")]},
{"id":"igd-b5","name":"International Law","num":5,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Public International Law","Nicholas Tsagourias",lecture=True),C("Le droit international à travers l'actualité","Emmanuelle Tourme-Jouannet",language="fr"),C("International Trade Law & the WTO","Stefania Bernabe, Jorge Castro"),C("International Crime and Punishment","Stuart Maslen"),C("International Law and International Organizations","Stuart Maslen"),C("Outer Space Law, Security & Diplomacy","Scott Millwood")]},
{"id":"igd-b6","name":"Strategy, Leadership and Management for Diplomacy","num":6,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Cultural Diplomacy Beyond the National Interest","Francesco Bandarin"),C("The Weaponization of Soft Power","Pierre Buhler"),C("Science and Tech Diplomacy","Stéphanie Balme"),C("Art et relations internationales","Frédéric Ramel, Grégory Bonnefont",language="fr"),C("Diplomacy and Global Economy","Paolo Guerrieri"),C("The Politics of Global Food Security","Christopher Hegadorn"),C("Building a Feminist International System","Cristina Gallach, Silvana Koch-Mehrin"),C("Diplomatic Engineering and Political Advising","Jacques Audibert"),C("Strategy in Governmental Diplomacy and Non-Governmental Advocacy","Bruno Stagno Ugarte"),C("Art of Peace: Mediation & Negotiation","Arthur Boutellis, Anne Savey"),C("Peace Mediation & Conflict Resolution","Charles Tenenbaum"),C("Diplomacy, Defense and Intelligence","Hugo Meijer"),C("International Sanctions in a Shifting Geopolitical Order","Clara Portela")]},
{"id":"igd-b7","name":"Policy Analysis III","num":7,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Evaluation of Public Policies","Clément Lacouette-Fougere"),C("European Climate and Energy Policies","Gilles Lepesant"),C("Comparative Education Policy","Beatriz Pont"),C("The Role of Central Banks","Howard Davies"),C("Equality, Discrimination, Affirmative Action","Daniel Sabbagh"),C("The EU in a Fractured World","Gustavo Martin Prada"),C("Development Co-Operation Policies","Frederik Matthys")]},
{"id":"igd-b8","name":"Strategy, Leadership and Management","num":8,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Management & Leadership in Development/Humanitarian Settings","Erma Manoncourt, Geneviève Begkoyian"),C("Crisis Management","Aurélien Lambert, Julia d'Astorg"),C("Understanding and Combatting Corruption","Sean Hagan"),C("From Compliance to Impact: Transforming CSR","Maureen Ravily, Iris Levy"),C("Managing International Negotiations","Jack Williams"),C("Strategic Planning in International Organizations","Oliver Brown")]},
{"id":"igd-b9","name":"Diplomacy and Foreign Policy","num":9,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Arm Twisting the Devil","Staffan de Mistura",lecture=True),C("Principles of Wartime Diplomacy","Dmytro Kuleba"),C("The EU as a Defence Actor","João Cravinho"),C("European Diplomacy in Practice","Nicu Popescu"),C("EU Diplomacy and Foreign Policy","Luigi Lonardo"),C("US Diplomacy and Foreign Policy since WWII","Jorge Castañeda"),C("Foreign Policy in Latin America","Guillaume Long"),C("The Role of the EU in the Asia-Pacific","Gunnar Wiegand"),C("China's Diplomacy & the Global South","Alvaro Mendez, Chris Alden"),C("Foreign Policies in the Middle East","Mohamed-Ali Adraoui")]}
]})

# MIEP
d["programs"].append({"id":"economic","name":"International Economic Policy","shortName":"MIEP","color":"#27ae60","scientificAdvisor":"Thierry Mayer",
"blocks":[
{"id":"iep-b1","name":"International Trade","num":1,"semester":"Fall","year":1,"rule":"mandatory","courses":[C("International Trade","Mélanie Laloum")]},
{"id":"iep-b2","name":"International Finance","num":2,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("The New Order in Global Economy and Finance","Carlo Monticelli"),C("Global Financial Regulation","Howard Davies",lecture=True),C("Geoeconomics and Diplomacy","Victor Luiz do Prado")]},
{"id":"iep-b3","name":"International Macroeconomics","num":3,"semester":"Spring","year":1,"rule":"mandatory","courses":[C("International Macroeconomics","Thomas Alexis Grjebine")]},
{"id":"iep-b4","name":"Sustainable Economy","num":4,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Climate Change Economics","Fréderic Reynes"),C("Global Economic Inequalities and Equitable Growth","Laurent Simula")]},
{"id":"iep-b5","name":"International Finance and Trade","num":5,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Managing Sovereign Debt","Jean-Pierre Landau"),C("The Role of Central Banks","Howard Davies")]},
{"id":"iep-b6","name":"Sustainable Economics and Macroeconomics","num":6,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Introduction to Green Finance","Jean-Stéphane Mesonnier"),C("Economic Policies in Times of Crisis","Fabrizio Pagani")]}
]})

# MIDV
d["programs"].append({"id":"development","name":"International Development","shortName":"MIDV","color":"#e67e22","scientificAdvisor":"Justine Knebelmann",
"blocks":[
{"id":"dev-b1","name":"Economics of International Development","num":1,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Development Economics","Matthieu Teachout"),C("Economics of Development","Jérôme Sgard")]},
{"id":"dev-b2","name":"Policies and Institutions of Development","num":2,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Development Cooperation within International Relations","Stefano Manservisi"),C("Development for Peace: Thinking Politically","Juana de Catheu"),C("Gender and Development","Maxime Forest"),C("State Institutions and Socio-economic Development","Gaël Raballand, Diane Zovighian")]},
{"id":"dev-b3","name":"Development Finance","num":3,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Fiscal and Social Policies in Developing Countries","Justine Knebelmann"),C("Sustainable Finance: the Power of Finance to Do Good","Concepcion Aisa"),C("Financing Development","James Bond, Ivan Zelenco")]},
{"id":"dev-b4","name":"Development Management & Evaluation","num":4,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Approaches to Project Management","Saskia Ravesloot, Rachel Brock"),C("Rethinking Partnerships for Greater Impact","Sophie Le Mouel Picone"),C("Evaluating Development - The Fundamentals","Helene Juillard"),C("Evaluating Human Capital Policies","Simon Briole, Quentin Daviot"),C("Impact Evaluation","Thomas Escande")]},
{"id":"dev-b5","name":"Applied Economics and Finance","num":5,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("International Trade and Sustainable Development","Olivier Cattaneo"),C("Financing Sustainable Development in the Global South","Elise Dufief, Ben Katoka"),C("Development Banking and Official Development Agencies","Alvaro Artigas"),C("Country Development Strategies","William Mako"),C("The Future of Climate Diplomacy","Thierry Watrin")]},
{"id":"dev-b6","name":"Advanced Topics of Development","num":6,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Corruption and Anticorruption","Elsa Foucraut, Diane Zovighian"),C("Global Poverty","Olivier de Schutter"),C("Technology for Global Challenges","Emmanuel Letouze"),C("Access to Energy in Developing Countries","Philippe Copinschi, Alexandre Galicier")]}
]})

# MHRHA
d["programs"].append({"id":"humanrights","name":"Human Rights and Humanitarian Action","shortName":"MHRHA","color":"#8e44ad","scientificAdvisor":"Antoine Bernard & Bruno Stagno Ugarte",
"blocks":[
{"id":"hr-b1","name":"Human Rights Foundations I","num":1,"semester":"Fall","year":1,"rule":"mandatory","courses":[C("Introduction to International Human Rights Law","William Schabas",lecture=True)]},
{"id":"hr-b2","name":"Human Rights and Global Economics","num":2,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Economic, Social and Cultural Rights","Sylvain Aubry, Katharina Rall",lecture=True),C("Human Rights and Sustainable Development","Katharina Rall",lecture=True)]},
{"id":"hr-b3","name":"Human Rights Foundations II","num":3,"semester":"Spring","year":1,"rule":"mandatory","courses":[C("Human Rights and Humanitarian Action: Actors and Mechanisms","Elodie Andrault, Antoine Bernard, William Schabas")]},
{"id":"hr-b4a","name":"Advocacy and Negotiation","num":"4A","semester":"Spring","year":1,"rule":"pick1from4","courses":[
C("Advocacy: Philosophy and Practice","Lex Paulson"),C("Introduction to Negotiation","Tina Robiolle"),C("Documenting, Reporting and Campaigning on HR","Salvatore Sagues")]},
{"id":"hr-b4b","name":"Law and Security","num":"4B","semester":"Spring","year":1,"rule":"pick1from4","courses":[
C("Women's Resistance against Violence","Sacha Koulaeva, Tchérina Jerolon"),C("International Law in Fragile States (MENA)","Alia Aoun"),C("Migration and Human Rights","Sergio Carrera"),C("Gender in Emergencies","Isadora Quay"),C("The Ethics of War","Ariel Colonomos"),C("Génocides et violences extrêmes","Jacques Semelin",language="fr"),C("Capstone: International Law in Action","Sharon Weil, Omer Shatz")]},
{"id":"hr-b4c","name":"Dilemmas and Challenges","num":"4C","semester":"Spring","year":1,"rule":"pick1from4","courses":[
C("Gender & Conflict: A HR Perspective","Elisabeth Marteu"),C("Case Studies on HR Protection: UN Security Council","Bruno Stagno Ugarte"),C("Introduction to Humanitarian Action","Elodie Andrault"),C("International Aid and Global Health","Serge Breysse, Camille Russo")]},
{"id":"hr-b5","name":"Politics and Human Security - Advanced","num":5,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("ESCER in Practice","Sylvain Aubry, Sarah Jameson, Katharina Rall"),C("HR Impact of Countering Terrorism","Anne Charbord"),C("Child Protection in Humanitarian Action","Aïda Diop, Laurène Graziani"),C("Management of Humanitarian Operations","Yvan Conoir"),C("Humanitarian Action: Issues and Perspectives","Sébastien Trives"),C("Victims' Rights, International Criminal Law","Jeanne Sulzer"),C("Mass Cultural Violations/Crimes in Int. Law","Hirad Abtahi")]},
{"id":"hr-b6a","name":"Advocacy and Negotiation (Advanced)","num":"6A","semester":"Spring","year":2,"rule":"pick1from6","courses":[
C("Humanitarian Diplomacy and Negotiation","Alain Lempereur, Michele Pekar"),C("Advocacy & Organizing: Building Power for Change","Natasa Corbic"),C("Strategic Nonviolent Action","Felip Daza"),C("Art And Human Rights","Fiana Gantheret")]},
{"id":"hr-b6b","name":"Law and Security (Advanced)","num":"6B","semester":"Spring","year":2,"rule":"pick1from6","courses":[
C("Engaging Armed Groups on IHL Norms","Stuart Maslen"),C("Women, Peace & Security","Mireia Cano Vinas"),C("Humanitarian Action and Migration","Reem Mussa"),C("Technology, HR, Humanitarian Action","Maria Gabriellsen Jumbert")]},
{"id":"hr-b6c","name":"Investigations / Project Management / M&E","num":"6C","semester":"Spring","year":2,"rule":"pick1from6","courses":[
C("Investigate, Expose, Change","Sacha Koulaeva"),C("Project Management and Evaluation of Humanitarian Action","Christelle Eyraud, Marianne Viot"),C("NGO & Management","Vincent Pradier"),C("Sexual & Gender-Based Violence in Conflict Zones","Nazand Begikhani")]}
]})

# MENP
d["programs"].append({"id":"environment","name":"Environmental Policy","shortName":"MENP","color":"#16a085","scientificAdvisor":"Shiv Someshwar",
"blocks":[
{"id":"env-b1","name":"Environmental Economics","num":1,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("Environmental Economics: Policy, Damages and Distribution","Katrin Millock",lecture=True),C("Natural Resource Economics","Louis-Gaëtan Giraudet",lecture=True)]},
{"id":"env-b2","name":"Sciences and Policies","num":2,"semester":"Fall","year":1,"rule":"pick1","courses":[
C("From Climate Sciences to Climate Intervention?","Anni Määttänen"),C("Major Oceanic Environmental Challenges","Damien Cardinal, Sabrina Speich, Cedric Cotte"),C("Ecological Science and Nature Based Solutions","Sébastien Barot"),C("Critical Political Ecology of Water","Julie Trottier"),C("Climate Geopolitics","François Gemenne"),C("Climate Justice","Anabella Rosemberg")]},
{"id":"env-b3","name":"Climate","num":3,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Climate Geopolitics","François Gemenne"),C("Adaptation to Climate Change in SIDS","Carola Kloeck, Ellen Ledger"),C("Critical Political Ecology of Desalination","Isabel Ruck"),C("Biodiversity and Climate Change","Musonda Mumba"),C("Global Warming: Identification and Mitigation","Yamina Saheb")]},
{"id":"env-b4","name":"Governance","num":4,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Théories et politiques de la décroissance","Luc Semal",language="fr"),C("Ocean Governance and Marine Policy","Glen Wright, Julien Rochette"),C("Global Water Governance","Xavier Leflaive, Anna Dupont"),C("Droit de l'environnement","Luca d'Ambrosio",language="fr"),C("Tracking Climate Negotiations","Agostino Inguscio et al."),C("Governing the Commons","Frédéric Amiel"),C("Politics of the Anthropocene","Brendan Coolsaet")]},
{"id":"env-b5","name":"Environmental Management","num":5,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Sustainable Transport","Michel Noussan"),C("Raising Climate Impacts as Public Concern","Christophe Buffet et al."),C("Soils Matter: Contribution to SDGs","Jean-Luc Chotte"),C("Environmental and Climate Litigation","Marta Torre Schaub"),C("Sufficiency Philosophy, Politics and Economics","Yamina Saheb")]},
{"id":"env-b6","name":"Sustainable Finance","num":6,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Financing Water for Sustainable Development","Benjamin Gestin, Xavier Leflaive"),C("Financing Environmental Projects","Pierre Dechamps"),C("Finance and Nature","Camille Maclet"),C("Urban Climate Finance","Priscilla Negreiros, Emmanuelle Nasse Bridier"),C("The Future of Climate Diplomacy","Thierry Watrin")]}
]})

# MIET
d["programs"].append({"id":"energy","name":"International Energy Transitions","shortName":"MIET","color":"#d35400","scientificAdvisor":"",
"blocks":[
{"id":"iet-b1","name":"Dilemmas of Energy Transitions","num":1,"semester":"Fall","year":1,"rule":"mandatory","courses":[C("Dilemmas of Energy Transitions","Giacomo Luciani")]},
{"id":"iet-b2","name":"Energy Economics","num":2,"semester":"Fall","year":1,"rule":"mandatory","courses":[C("Energy Economics","Capucine Nobletz, Anna Creti, Edouard Civel")]},
{"id":"iet-b3","name":"Energy Markets","num":3,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Energy Markets","Eleanor Morrison et al."),C("Network Energies: Economics of Electricity","Eleanor Morrison, Timon Dubbeling")]},
{"id":"iet-b4","name":"Energy Governance","num":4,"semester":"Spring","year":1,"rule":"pick1","courses":[
C("Energy Security","Anne-Sophie Corbeau"),C("EU ETS & CBAM for Net-Zero 2050","Thierry Bros"),C("Nuclear Energy Fundamentals","Valérie Faudon, Frank Carre"),C("International Natural Gas Markets","Coby van der Linde, Luca Franza"),C("Oil and Gas Industry","Arash Farnoosh")]},
{"id":"iet-b5","name":"Energy Geopolitics, Finance and Law","num":5,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("Energy Landscape Analysis","Thierry Bros"),C("International Petroleum Law and Contracts","Carlos Bellorin")]},
{"id":"iet-b6","name":"Tools and Technologies for Energy Transitions","num":6,"semester":"Spring","year":2,"rule":"pick1","courses":[
C("System Integration of Renewable Electricity","Arthur Henriot, Elsa Merckel"),C("The Role of Hydropower","Heymi Bahar")]}
]})

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)

tc = sum(len(b["courses"]) for p in d["programs"] for b in p["blocks"])
tb = sum(len(p["blocks"]) for p in d["programs"])
print(f"Written: {len(d['programs'])} programs, {tb} blocks, {tc} courses")
