

                         THE EGYPTIAN ORACLE SOURCE CODE
			       MINUS THE TEMPLE
                                 Version 1.4

                               14 December 2011
                       Jeffrey Jacobson, jeff@publicvr.org
                                 617-435-0517                          


This package contains the source code for the Egyptian Oracle software, but
without the virtual Egyptian Temple. It only has the doors and the floor plan of
the temple, but it does have the priest, the boat, and all the controls working

    The complete source, WITH the temple, is available upon request.

    For the precompiled executable with the temple, go to

    	http://egyptianoracle.wikispaces.com/executable

    For a general introduction to the project, refer to 
    
        http://publicvr.org/html/pro_oracle.html
    
    Please make note of the legal notice attached in this folder. it applies
    equally to the open source and to the executable:
    
        OracleOpenSourceEULA.pdf
    
    For documentation on the source code, look in this subfolder

    	Documentation/OracleSourceGuide-v3.pdf

    The most up to date documentation will always be at

    	http://egyptianoracle.wikispaces.com/source
    
    TO OPEN THE SOURCE CODE, Open the file

       Unity/Assets/animated_non-toon.unity

       


THE FOLLOWING NOTES ARE LIKELY TO BE OUT-OF-DATE COMPARED TO WHAT IS ON THE WEB
SITE.

CHANGES FROM THE ORIGINAL VERSION ZERO (which is avilable upon request)

    Eliminated the lip movments based on voice input. 

    Elimianted the *.bat script formerly needed to launch the application. 

    Forced a consistent frame rate, regardless of machine speed.

    Fixed a number of problems with the animations

    Rebalanced the  of music and ambient sounds

KNOWN PROBLEMS

    After the priest 1st comes out of the inner sanctuary, using the
    control to move his head causes it to spin crazily. The problem
    goes away the first time you move his arms.
   
    We need a way to exit the software gracefully, instead of killing
    the window.  That may be why killing the software repeatedly
    causes something bad to build up in the  operating system,
    eventually requiring a reboot.


SYSTEM REQUIREMENTS

    PC running Windows 7
    Processor equivalent to at least two cores at 2.0 GHZ Intel Xeon
    Video card at least equal to a geForce 9800 gt with 512K RAM
    xbox 360 controller

INSTALLATION

    Unzip OraclePublic-vX.zip
    Move the folder OraclePublic wherever you want it to go.
    Attach a digital projector to your computer and aim it at the wall.
    Make sure that your Xbox 360 controller is plugged into a USB port.

LAUNCH

    Open the folder OraclePublic
    Double-click EgyptianOracle.exe
    A dialogue box will appear.
    Select the resolution you want for your projector.
    Be sure to un-check the box that would make the software run in windowed mode. 
    click the "Play!" button to launch the application
    Wait a couple of minutes, it has a lot to load.
    When the software starts, you should see the front of the Temple.

OPERATION

  Transitions

     As described in the script, there are several scene transitions. Pressing
     F0 or F10  will set everything back to the beginning, in front of
     the Temple.  Pressing  any of the the other function keys will
     trigger the transition from one scene to another. Ordinarily
     these are done in order:

     F1 -  from the front into the courtyard.
     F2 -  from the courtyard into the Festival Hall.
     F3 -  focus on the offering table
     F4 -  move into position to interact with the priest
     	   pressing this button also brings the procession out of the
	   sanctuary  and into the  Festival Hall
     F4 -  move everything from the  Festival Hall to the courtyard
     F5 -  move everything from the courtyard out to the front
     F6 -  fade to black

  Boat Controls

     Use the four-way rocker switch.
     
     left  -  to select a person or thing on the LEFT side of the screen
     right -  to select the person or thing on the RIGHT side of the screen
     up    -  to signal approval
     down  -  to signal disapproval

  Priest Controls

     Use the left trigger to slow down all other movements. The futher it 
     is depressed, the slower movements get. 

     The POV on the left controls his head.  

     The POV  on the right controls his arms.
     	 left - gesture with both  hands to his right
	 right- gesture with both hands to his left
	 up -   gesture with both hands forward
	 down - gesture with both hands toward himself

     Button Y - raises his hand and arm up, pointing forward.
     	        All of the other arm motions work and are blended
		with this position.

     Button B - puts his hand down by his side


****** CREDITS *****

SENIOR STAFF

    Jeffrey Jacobson, Ph.D. ( jeff at publicvr.org,
    http://planetjeff.net ) – Project and technical
    management. Evaluation design and analysis. Configuration
    management.  Interim and final reports. Distribution websites.

    Robyn Gillam, D.Phil. ( gillam at yorku.ca ) - Egyptology
    research. Provided source materials, constraints and an educated
    viewpoint during our creative process.

    Brad Shur ( sunrisepuppets at gmail.com ) Our puppeteer for all
    performances. Gave invaluable advice and insight on the
    dramaturgical needs of the performance.

    Friedrich Kirschner ( friedrich at zeitbrand.net,
    http://zeitbrand.de/ ) Our programmer.  His extensive background
    in film and previous experience with digital puppetry was crucial
    and very welcome.

    David Hopkins (davidhopkins3000 at gmail.com ) Artwork and
    animation.  The remarkably beautiful Temple was also his work from
    a different project.

    Kerry Handron (khandron at gmail.com ) Leader of the narrative
    team.  Developed and managed all of the performances of the
    Carnegie Museum of natural history. Gathered the data, there.  Was
    the life actress all of their shows.


PRACTICAL CONTRIBUTORS

    Asa Gray ( asa.gray at gmail.com, http://asa-gray.com/ ) Created
    the original music for performance as well as ambient sounds for
    the Temple.

    Jon Hawkins ( jhawkinsmusic at gmail.com ) Rebalanced the sounds
    for the performance to better work with Nambiar’s sound system.

    Brenda Huggins ( brenda.l.huggins at gmail.com ) Was the live
    actress in all of our shows and assisted Brad with Making final
    adjustments to the script.

    Michael List - Was the puppeteer for the Carnegie Museum shows.

    Ajayan Nambiar ( ajayandn at gmail.com ) Engineered the traveling
    kit for performances, which features a surround sound
    system. Created sound effects in the music and ambient sound of
    the Temple to give a greater sense of depth and realism.

    Natthaphol Likhitthaworn ( aries15041985 at hotmail.com ) Improved
    the animations and software performance. His dual ability to do
    artwork and programming is quite valuable.

    Ken Hargrove, Heather Bloss, Ted Grindrod - Independent evaluators
    of the performances.

    Brianna Plaud ( briannaplaud at gmail.com ) Made the costume worn
    by the actress in the Boston area performances.


ADVISORY BOARD

    Christopher Innes, D. Phil. ( prof.innes at gmail.com ) Assisted
    in efforts to gain additional funding. Facilitated the live
    performance at York University.

    John Baek, Ph.D. ( johnybaek at gmail.com ) Gave valuable advice
    on the evaluation protocols.

    Michael Nitsche, Ph.D.( michael.nitsche at lcc.gatech.edu,
    http://www.lcc.gatech.edu/~nitsche/ ) Gave valuable advice on the
    software and the production in general.

    Lowry Burgess, Prof ( lb30 at andrew.cmu.edu,
    http://artscool.cfa.cmu.edu/~burgess/ ) – Gave valuable advice on
    the psychological and aesthetic impact of the show.  Assisted with
    securing Institutional Review Board Support for our evaluation
    efforts.

    Semi Ryu, Ph.D. ( sryu2 at vcu.edu, http://www.semiryu.net/ )–
    Gave valuable advice on the dramatic structure of the production
    and possibilities for further improvement.


INSTITUTIONAL

    PublicVR (Boston, http://publicvr.org ) Lead institution for the
    project.  Provided administrative support, additional funding, and
    significant in-kind support.

    Puppet Showplace Theater (Brookline, MA,
    http://www.puppetshowplace.org/ ) Provided performance venue for
    the April 19th dress rehearsal and May 20 performance. Provided
    crucial staffing (Brad Shur.

    Carnegie Museum of Natural History (Pittsburgh,
    http://www.carnegiemnh.org/ ) Provided an excellent venue,
    educational context, audiences, and evaluation.

    William Diamond Middle School (Lexington, MA,
    http://lps.lexingtonma.org/diamondms) - Provided both venue and
    data gathering for the September 19 performance. Assisted with
    development of testing protocol.

    Boston Cyberarts (AXIOM) (Boston, http://bostoncyberarts.org/
    )Provided a venue for the May 1st performance.

    Boston Children’s Museum ( http://www.bostonkids.org/ ) Simulcast
    the May 1st performance into their exhibit space.

    Grid Institute ( http://mediagrid.org/ ) Provided a performance
    time, and an excellent audience for the May 13th performance at
    the immersive education conference.

    Boston College (http://www.bc.edu/ ) Provided the
    performance-space for the May 13th performance.




