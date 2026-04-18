import requests
from bs4 import BeautifulSoup
import os
import time

def scrape_wiki():
    # 1. Ek folder banate hain taake saari 100 files ek jagah save hon
    folder_name = "psychology_dataset"
    os.makedirs(folder_name, exist_ok=True)

    # 2. Tumhare 100 Topics ki list
    topics = [
        "Consciousness", "Subconscious", "Unconscious_mind", "Preconscious", "Self-awareness", 
        "Theory_of_mind", "Qualia", "Sentience", "Stream_of_consciousness_(psychology)", 
        "Altered_state_of_consciousness", "Lucid_dreaming", "Mindfulness", "Metacognition", 
        "Introspection", "Default_mode_network", "Cognitive_science", "Philosophy_of_mind", 
        "Mind–body_problem", "Dualism_(philosophy_of_mind)", "Hard_problem_of_consciousness", 
        "Panpsychism", "Epiphenomenalism", "Human_nature", "Evolutionary_psychology", 
        "Behavioral_ecology", "Sociobiology", "Human_behavior", "Blank_slate", 
        "Nature_versus_nurture", "Evolutionary_anthropology", "Survival_instinct", 
        "Herd_behavior", "Personality_psychology", "Big_Five_personality_traits", 
        "Extraversion_and_introversion", "Openness_to_experience", "Conscientiousness", 
        "Agreeableness", "Neuroticism", "Dark_triad", "Narcissism", 
        "Machiavellianism_(psychology)", "Psychopathy", "Self-esteem", "Self-efficacy", 
        "Locus_of_control", "Perfectionism_(psychology)", "Resilience_(psychological)", 
        "Grit_(personality_trait)", "Emotion", "Feeling", "Affect_(psychology)", 
        "Happiness", "Sadness", "Anger", "Fear", "Disgust", "Surprise_(emotion)", 
        "Anxiety", "Guilt_(emotion)", "Shame", "Jealousy", "Envy", "Love", "Hate", 
        "Awe", "Nostalgia", "Boredom", "Curiosity", "Emotional_intelligence", 
        "Emotional_regulation", "Moral_psychology", "Ethics", "Altruism", 
        "Prosocial_behavior", "Empathy-altruism", "Reciprocal_altruism", "Moral_development", 
        "Moral_reasoning", "Cognitive_dissonance", "Moral_disengagement", "Bystander_effect", 
        "Conformity", "Obedience_(human_behavior)", "Stanford_prison_experiment", 
        "Milgram_experiment", "Deindividuation", "Groupthink", "Prejudice", "Stereotype", 
        "Discrimination", "Implicit_bias", "Halo_effect", "Horn_effect", "Attribution_bias", 
        "Fundamental_attribution_error", "Self-serving_bias", "Cognition", "Perception", 
        "Attention", "Memory", "Learning", "Thought", "Problem_solving", "Decision-making", 
        "Cognitive_bias", "Heuristic", "Confirmation_bias", "Anchoring_(cognitive_bias)", 
        "Dunning–Kruger_effect"
    ]

    print(f"Total topicssssssssss to scrape: {len(topics)}\n")

    # We add a 'User-Agent' so Wikipedia doesn't block the request
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

    for topic in topics:
        # Format the URL
        formatted_topic = topic.replace(' ', '_')
        url = f"https://en.wikipedia.org/wiki/{formatted_topic}"

        # 3. Get the webpage content
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find the main title safely
            title_tag = soup.find(id="firstHeading")
            title = title_tag.text if title_tag else topic
            
            # 4. Extract all paragraphs
            paragraphs = soup.find_all('p')
            
            full_text = ""
            for p in paragraphs:
                # Cleaning extra whitespace and adding to our string
                text = p.get_text().strip()
                if text:
                    full_text += text + "\n\n"
            
            # Clean title for saving file (removes characters that Windows doesn't allow in file names)
            safe_title = title.replace("/", "_").replace("\\", "_")
            file_path = os.path.join(folder_name, f"{safe_title}.txt")
            
            # Save to file
            if full_text:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(full_text)
                    print(f"[Done] Saved: {file_path}")
            else:
                print(f"[Warning] No text found for {title}")
                
        else:
            print(f"[Error] Could not find page for: {topic} (Status: {response.status_code})")
        
        # 1 second delay taake Wikipedia block na kare
        time.sleep(1)

if __name__ == "__main__":
    scrape_wiki()
    print("\nScraping Complete! Saari files 'psychology_dataset' folder mein hain.")