import os

# Create the corpus directory if it doesn't exist
corpus_dir = "corpus"
os.makedirs(corpus_dir, exist_ok=True)

# 50 facts about space exploration to act as our corpus
facts = [
    "The first artificial Earth satellite was Sputnik 1, launched by the Soviet Union in 1957.",
    "Yuri Gagarin became the first human in space in 1961.",
    "The Apollo 11 mission landed the first humans on the Moon in 1969.",
    "Neil Armstrong and Buzz Aldrin were the first two humans to walk on the lunar surface.",
    "The International Space Station (ISS) has been continuously occupied since November 2000.",
    "Voyager 1 is the farthest human-made object from Earth, having entered interstellar space.",
    "The Hubble Space Telescope was launched into low Earth orbit in 1990.",
    "Mars rovers like Curiosity and Perseverance have discovered evidence of ancient water on Mars.",
    "The James Webb Space Telescope (JWST) is the most powerful telescope ever launched into space.",
    "SpaceX was the first private company to send a spacecraft to the ISS.",
    "The Saturn V rocket remains the tallest, heaviest, and most powerful rocket ever brought to operational status.",
    "Laika, a Soviet space dog, was one of the first animals in space and the first to orbit Earth.",
    "Valentina Tereshkova was the first woman in space, flying aboard Vostok 6 in 1963.",
    "The Space Shuttle program had 135 missions between 1981 and 2011.",
    "Jupiter's moon Europa is considered a prime candidate in the search for extraterrestrial life.",
    "Saturn's moon Titan is the only moon in the solar system with a dense atmosphere.",
    "The Voyager Golden Records contain sounds and images portraying the diversity of life on Earth.",
    "The speed of light in a vacuum is approximately 299,792 kilometers per second.",
    "A light-year is the distance that light travels in a vacuum in one Julian year.",
    "The observable universe is estimated to be about 93 billion light-years in diameter.",
    "Black holes are regions of spacetime where gravity is so strong that nothing can escape.",
    "The event horizon is the boundary defining the region of space around a black hole from which nothing can escape.",
    "Neutron stars are the collapsed cores of massive supergiant stars.",
    "Pulsars are highly magnetized rotating neutron stars that emit beams of electromagnetic radiation.",
    "Quasars are extremely luminous active galactic nuclei powered by supermassive black holes.",
    "Exoplanets are planets that orbit stars outside our solar system.",
    "The Kepler space telescope discovered thousands of exoplanets.",
    "TRAPPIST-1 is an ultra-cool red dwarf star with seven Earth-sized planets.",
    "Proxima Centauri b is the closest known exoplanet to the Solar System.",
    "The Milky Way is a barred spiral galaxy containing 100 to 400 billion stars.",
    "The Andromeda Galaxy is the closest major galaxy to the Milky Way.",
    "Dark matter is a hypothetical form of matter thought to account for approximately 85% of the matter in the universe.",
    "Dark energy is an unknown form of energy that affects the universe on the largest scales, driving its accelerating expansion.",
    "The Big Bang theory is the prevailing cosmological model for the observable universe from the earliest known periods through its subsequent large-scale evolution.",
    "Cosmic microwave background radiation is electromagnetic radiation left over from an early stage of the universe.",
    "The Oort cloud is a theoretical cloud of predominantly icy planetesimals proposed to surround the Sun.",
    "The Kuiper belt is a circumstellar disc in the outer Solar System, extending from the orbit of Neptune.",
    "Pluto was reclassified from a planet to a dwarf planet by the IAU in 2006.",
    "Ceres is the largest object in the asteroid belt and the only dwarf planet located in the inner solar system.",
    "Solar flares are sudden flashes of increased brightness on the Sun, usually observed near its surface.",
    "A solar eclipse occurs when a portion of the Earth is engulfed in a shadow cast by the Moon which fully or partially blocks sunlight.",
    "A lunar eclipse occurs when the Moon moves into the Earth's shadow.",
    "Comets are cosmic snowballs of frozen gases, rock, and dust that orbit the Sun.",
    "Asteroids are rocky, airless remnants left over from the early formation of our solar system.",
    "Meteoroids are significantly smaller than asteroids, ranging in size from small grains to one meter wide.",
    "When a meteoroid enters the Earth's atmosphere, it burns up and produces a streak of light called a meteor.",
    "If a meteor survives its passage through the atmosphere and hits the ground, it is called a meteorite.",
    "The habitability zone, or Goldilocks zone, is the range of orbits around a star where a planetary surface can support liquid water.",
    "Astrobiology is the study of the origins, early evolution, distribution, and future of life in the universe.",
    "The Drake equation is a probabilistic argument used to estimate the number of active, communicative extraterrestrial civilizations in the Milky Way galaxy."
]

for i, fact in enumerate(facts):
    filename = os.path.join(corpus_dir, f"fact_{i+1}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(fact)

print(f"Successfully generated {len(facts)} documents in the '{corpus_dir}' directory.")
