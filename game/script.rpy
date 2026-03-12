# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define k = Character("KKCYBER")
define s = Character("Seeder")
define d = Character("Doctor")
define m = Character("Survivor")
define z = Character("Zombie")
default persistent.ending_1 = False
default persistent.ending_2 = False
# The game starts here.

label start:
        play music 'normalized/swaying-ocean-in-the-dark-night.mkv'
        scene neighbourhood
        show nervous
        k "Seeder!"
        k "We have to get out of here!"
        k "The virus outbreak has started!"
        s "Just..."
        s "One thing first..."
        k "Seeder! We don't have time!"
        k "You're really hurt"
        k "We have to hurry!"
        s "It's my return present..."
        show chocolate
        s "This chocolate..."
        s "Contains my true feelings for you...!"
        hide chocolate
        hide nervous
        scene backstory with fade:
                matrixcolor SaturationMatrix(0)
        "There was a new disease that allowed the dead to live again."
        "At first, many were elated to have their loved ones survive after death."
        "But we quickly realised that wasn't the case."
        "The disease began to spread and the government was forced to take action."
        "Anyone who came in contact with a contaminated individual was forced into quarantine."
        "And the contaminated indivuals were laid to rest."
        "Refusing to obey government orders, many kept their contamination secret in order to live with their loved ones."
        "Many government workers were lax on safety and became contaminated themselves."
        "And many simply wanted to watch the world burn, and purposefully spread their contamination."
        "Eventually, we reached a tipping point."
        "One which we could never return from..."
        scene neighbourhood with fade
        show nervous
        s "This chocolate..."
        s "Contains my true feelings for you...!"
        s "So please..."
        s "Take it..."
        s "And leave me here..."
        k "Wha..."
        hide nervous
        show angry
        k "What are you talking about!?"
        k "This isn't the time for this...!"
        k "This isn't the time for jokes!!!"
        k "We're gonna get out of here together!"
        k "And then... if you're lucky..."
        hide angry
        show kind
        k "I'll give you another chance to give me that chocolate."
        s "I'm sorry..."
        s "It's too late for me... look..."
        hide kind
        show nervous
        with vpunch
        k "No... you were bitten!?"
        k "Was it when-"
        hide nervous
        scene mall with fade
        show zombie
        s "Stay away from her!"
        play sound 'slash.mp3'
        with vpunch
        s "Gah!"
        hide zombie
        scene neighbourhood with fade
        show nervous
        s "Please... accept my chocolate \[feelings\] and go..."
        s "I want you to survive..."
        s "And to find happiness one day..."
        hide nervous
        menu:
                "Seeder... I won't forget you...":
                        jump alone
                "I can't find happiness without you, Seeder!":
                        jump together
                "There has to be another way..." if persistent.ending_1 and persistent.ending_2:
                        jump good_end
label alone:
        show crying
        k "Seeder..."
        k "I won't forget you..."
        k "I..."
        k "My feelings too..."
        k "They were real..."
        k "Chuu..."
        k "Goodbye, Seeder..."
        scene outside with fade
        k "It's just a little bit further to the shelter..."
        k "I can make it... Because I have Seeder's feelings with me..."
        k "I have to live on... I won't let seeder die for nothing..."
        show survivor
        m "Hey! You there!"
        m "Hurry!"
        k "Are you... from the shelter?"
        m "That's right, you're safe now."
        k "Thank... goodness..."
        hide survivor
        scene hospital with fade
        show doctor
        d "You're awake? That's good."
        d "Welcome to the shelter. I'm a volunteer doctor here."
        d "You've been through a lot, huh? Thankfully, we didn't find a single scratch on you!"
        d "You do have a fever, but we have you on antibiotics. You'll make a full recovery in no time!"
        d "Don't try to move around just yet though."
        d "A patients job is to focus on resting, okay?"
        stop music fadeout 6.0
        hide doctor 
        with fade
        play music 'normalized/lose-sight-of-q.mkv' fadein 2.0
        "Later that night..."
        k "My head is pounding..."
        k "And... I'm so hungry..."
        k "It feels like I've had a few too many modelos..."
        k "My thoughts are getting fuzzier..."
        k "It's like I'm..."
        show doctor
        d "No, you were infected? How!?"
        play sound 'slash.mp3'
        with vpunch
        d "Gah!"
        hide doctor 
        k "Not enough..."
        k "Hungry..."
        show survivor
        m "No! Doctor!!"
        m "And to think... I wasn't brave enough to propose..."
        m "Die, beast!"
        play sound 'slash.mp3'
        with vpunch
        m "Gah!!!!!"
        hide survivor 
        k "More..."
        k "More!!!"
        "After that..."
        "It wasn't long until the shelter fell..."
        "And with it... The world."
        $ persistent.ending_1 = True
        jump gameend
label together:
        show nervous 
        k "There's no way, Seeder!"
        k "There's no way I can find happiness without you!"
        k "So even if you're infected..."
        k "Even if you become a monster..."
        k "I'll stay by your side!"
        hide nervous 
        show kind
        k "That's what any angel would do, right?"
        k "Now come on, stop being silly and let's go!"
        stop music fadeout 6.0
        scene outside with fade
        show nervous
        play music 'normalized/unexplored-land-q.mkv' fadein 1.0
        k "The shelter's no good. There's no way they'd let you in..."
        k "So that means we're going to have to get by on our own."
        k "It'll be fine as long as we're together, right?"
        s "*Huff huff*"
        s "Yeah, everything's gonna work out."
        hide nervous
        show kind 
        k "Let's take a break for now, okay?"
        k "Here, have some water."
        s "Thanks."
        k "..."
        s "KK... I don't think-"
        k "Don't say it, okay?"
        k "Let's check the map."
        k "We gotta find out where to go next."
        hide kind
        show survivor
        m "Hey, you two!"
        m "Wait, you're infected aren't you!?"
        m "I'm sorry, but I have no other choice!"
        k "Wait!"
        play sound 'slash.mp3'
        with vpunch
        m "Augh!"
        hide survivor
        show nervous
        k "I... I didn't want to have to do that..."
        k "I had no choice... right, Seeder?"
        hide nervous 
        show kind
        k "Right! Now, let's take a look at that map!"
        hide kind
        show zombie
        z "Grrrrr"
        k "You again..."
        k "This is all your fault!"
        k "Unforgiveable!"
        play sound 'slash.mp3'
        with vpunch
        k "Unforgiveable!"
        play sound 'slash.mp3'
        with vpunch
        k "Unforgiveable!"
        play sound 'slash.mp3'
        with vpunch
        k "Unforgiveable!"
        play sound 'slash.mp3'
        with vpunch
        k "Unforgiveable!"
        play sound 'slash.mp3'
        with vpunch
        hide zombie
        k "Haa... Haa..."
        show kind
        k "Are you okay, Seeder?"
        k "C'mon, let's get going."
        hide kind
        "They carried on, but with limited supplies and no access to medical attention"
        "It was only a matter of time until Seeder changed"
        "And when that time came, so did KK"
        "Until the end, they were together"
        "And afterwards, too."
        $ persistent.ending_2 = True
        jump gameend
label good_end:
        show crying
        k "No..."
        k "I can't let it end like this..."
        k "I won't!"
        hide crying
        show kind
        k "I'll save you Seeder!"
        k "And we'll get out of this together!"
        k "Just stay still while I gouge out your heart with this knife"
        show knife
        s "Wha-"
        play sound 'slash.mp3'
        with vpunch
        "Slash!"
        play sound 'slash.mp3'
        with vpunch
        "Gash!"
        play sound 'slash.mp3'
        with vpunch
        "Slice!"
        scene black with fade
        play music 'normalized/seaside-dreamer-q.mkv'
        k "Bi Biru Biru Biru Bi Biru Bi!"
        k "Oops! I bit my tongue!"
        k "Pi Piru Piru Piru Pi Piru Pi!"
        show kind with fade
        s "I'm... alive...?"
        k "Welcome back, stupid!"
        k "I figured if you died, that's probably good enough."
        k "You should be cured now!"
        k "So let's go to the shelter together, okay?"
        s "..."
        s "Right!"
        scene outside with fade
        show survivor
        m "You two! Hurry!"
        k "You're from the shelter, right?"
        m "That's right. Come with me and you'll be okay."
        ""
        m "So... Are you two like, together?"
        m "Or am I misunderstanding something?"
        "KK and Seeder" "Huh!?"
        scene hospital with fade 
        show survivor at left
        m "Doctor, two new patients!"
        m "But first..."
        show doctor at right:
                zoom 0.8
        d "What is it? Is there another emergency?"
        m "That's right. An emergency."
        m "An emergency of the heart!"
        m "Doctor, will you marry me?"
        d "Wha... Survivor..."
        d "Please... this is no time for that..."
        d "Oh, who am I kidding!? Of course I'll marry you!"
        centered "And they all lived happily ever after~!"
        jump gameend
label gameend:
return
