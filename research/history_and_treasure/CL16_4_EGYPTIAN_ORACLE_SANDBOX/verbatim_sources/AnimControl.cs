using UnityEngine;
using System.Collections;

public class AnimControl : MonoBehaviour {

	float tweenTime;
	float blendSpeed;
	float talkWeight;
	public float idleWeight = 0.25f;
	public float blendFactor = 2.0f;
	
	//buffers
	public int bufferSize=24;
	public int rAnalog_bufferSize=24;
	public int lAnalog_bufferSize=8;
	
	float[] triggerBuffer;

	float[] leftStickLRBuffer;
	float[] leftStickUDBuffer;

	float[] rightStickLRBuffer;
	float[] rightStickUDBuffer;
		
	
	public float bufferedTrigger;
	
	public float bufferedLeftStickLR;
	public float bufferedLeftStickUD;
	
	public float bufferedRightStickLR;
	public float bufferedRightStickUD;
	
	public string myAnimName;
	public string oldAnimName;

	public Transform myHead;
	public Transform mySpine;
	
	public Vector3 myVec;
	public Vector3 mySpineVec;
	public float spineRot = 20.0f;

	//debug
	public float currentWeight;
	public float oldWeight;
	public float currentTime;
	public float oldTime;
	public float triggerState;

	
	// Use this for initialization
	void Start () {

		triggerBuffer=new float[bufferSize];
		bufferedTrigger= 0.0f;

		leftStickLRBuffer=new float[lAnalog_bufferSize];
		bufferedLeftStickLR= 0.0f;

		leftStickUDBuffer=new float[lAnalog_bufferSize];
		bufferedLeftStickUD= 0.0f;

		rightStickLRBuffer=new float[rAnalog_bufferSize];
		bufferedRightStickLR= 0.0f;

		rightStickUDBuffer=new float[rAnalog_bufferSize];
		bufferedRightStickUD= 0.0f;
		
		myAnimName = "Idle_copy";
		oldAnimName = "Pointing_copy";
		
		//setup idle1 in base layer
		animation["Idle_copy"].blendMode=AnimationBlendMode.Blend;
		animation["Idle_copy"].layer = 1;
		animation["Idle_copy"].weight = 1.0f;

		
		animation[myAnimName].blendMode=AnimationBlendMode.Blend;
		animation[myAnimName].layer = 1;
		animation[myAnimName].weight = 0.0f;

		//in the beginning, we have no old animation!

		animation[oldAnimName].blendMode=AnimationBlendMode.Blend;
		animation[oldAnimName].layer = 1;
		animation[oldAnimName].weight = 0.0f;
		
		
		//talking animations - in layer 2
		animation["TalkForward_copy"].layer = 2;
		animation["TalkForward_copy"].weight = 0.0f;
		animation["TalkForward_copy"].blendMode=AnimationBlendMode.Blend;
		
		animation["TalkingToHimSelf"].layer = 2;
		animation["TalkingToHimSelf"].weight = 0.0f;
		animation["TalkingToHimSelf"].blendMode=AnimationBlendMode.Blend;
		
		animation["TalkingLeft"].layer = 2;
		animation["TalkingLeft"].weight = 0.0f;
		animation["TalkingLeft"].blendMode=AnimationBlendMode.Blend;
		
		animation["TalkingRight"].layer = 2;
		animation["TalkingRight"].weight = 0.0f;
		animation["TalkingRight"].blendMode=AnimationBlendMode.Blend;
		
			
	}
	
	// Update is called once per frame
	void Update () {

		//value updates
		blendSpeed=blendFactor*Time.deltaTime;
		tweenTime+=blendSpeed;

		//smooth joystick input
		bufferSticks();
		
		//animation updates	
		switchAnim();
		
		doBlending();
		
		doTalkBlending();
		
		///SAMPLING
		
		sampleAnims();	
		
		
		//debug
		currentWeight=animation[myAnimName].weight ;
		oldWeight=animation[oldAnimName].weight ;
		currentTime=animation[myAnimName].time ;
		oldTime=animation[oldAnimName].time ;


	}
	
	void bufferSticks(){
	
		//Trigger
		bufferedTrigger=0.0f;
		
		for (int i=0;i<bufferSize-1;i++){
		 	triggerBuffer[i]=triggerBuffer[i+1];
			bufferedTrigger+=triggerBuffer[i];
		}
		
		triggerBuffer[bufferSize-1]=Input.GetAxis("Trigger");
		bufferedTrigger = (bufferedTrigger+triggerBuffer[bufferSize-1])/bufferSize;		
		
		//Left Analog
		bufferedLeftStickLR=0.0f;
		
		for (int i=0;i<lAnalog_bufferSize-1;i++){
		 	leftStickLRBuffer[i]=leftStickLRBuffer[i+1];
			bufferedLeftStickLR+=leftStickLRBuffer[i];
		}
		
		leftStickLRBuffer[lAnalog_bufferSize-1]=Input.GetAxis("LeftAnalogLR");
		bufferedLeftStickLR = (bufferedLeftStickLR+leftStickLRBuffer[lAnalog_bufferSize-1])/lAnalog_bufferSize;		
		
		//do not buffer left stick's up/down
		bufferedLeftStickUD=Input.GetAxis("LeftAnalogUD");
		
		//Right Analog
		bufferedRightStickLR=0.0f;
		
		for (int i=0;i<rAnalog_bufferSize-1;i++){
		 	rightStickLRBuffer[i]=rightStickLRBuffer[i+1];
			bufferedRightStickLR+=rightStickLRBuffer[i];
		}
		
		rightStickLRBuffer[rAnalog_bufferSize-1]=Input.GetAxis("RightAnalogLR");
		bufferedRightStickLR = (bufferedRightStickLR+rightStickLRBuffer[rAnalog_bufferSize-1])/rAnalog_bufferSize;		

		bufferedRightStickUD=0.0f;
		
		for (int i=0;i<rAnalog_bufferSize-1;i++){
		 	rightStickUDBuffer[i]=rightStickUDBuffer[i+1];
			bufferedRightStickUD+=rightStickUDBuffer[i];
		}
		
		rightStickUDBuffer[rAnalog_bufferSize-1]=Input.GetAxis("RightAnalogUD");
		bufferedRightStickUD = (bufferedRightStickUD+rightStickUDBuffer[rAnalog_bufferSize-1])/rAnalog_bufferSize;		
		
	}
	
	void doHeadMove(){
	
		myVec.x=bufferedLeftStickLR * 60.0f;
		myVec.z=bufferedLeftStickUD * 45.0f;
		
		if (animation["Pointing_copy"].time>0.5f){
			
			//blend up spine Rotation
			mySpineVec.x+=blendSpeed*50.0f;
			//don't overshoot
			if (mySpineVec.x>animation["Pointing_copy"].time* spineRot){
				mySpineVec.x=animation["Pointing_copy"].time* spineRot;
			}
		}
		else{
			//blend back out
			if (mySpineVec.x>0.0f)
				mySpineVec.x-=blendSpeed*50.0f;
		}
		
		mySpine.Rotate(mySpineVec);
			
	
		myHead.Rotate(myVec);
	}
	
	
	
	
	void LateUpdate(){
	
		
		doHeadMove();	

	}
	
	
	
	void doTalkBlending(){
	
			animation["TalkingLeft"].time=0.0f;
			animation["TalkingLeft"].weight=0.0f;

			animation["TalkingRight"].time=0.0f;
			animation["TalkingRight"].weight=0.0f;

			animation["TalkForward_copy"].time=0.0f;
			animation["TalkForward_copy"].weight=0.0f;

			animation["TalkingToHimSelf"].time=0.0f;
			animation["TalkingToHimSelf"].weight=0.0f;

		talkWeight=0.0f;

		//animation[TalkForward_copy].time=Input.GetAxis("RightAnalogLR") ;
		//animation[TalkintToHimSelf].enabled=true;
		if (bufferedRightStickLR >0.0f){
			animation["TalkingLeft"].time=bufferedRightStickLR * animation["TalkingLeft"].clip.length;
			animation["TalkingLeft"].weight=bufferedRightStickLR *  1.0f;
			talkWeight+=bufferedRightStickLR *  1.0f;
		}else{
			animation["TalkingRight"].time=bufferedRightStickLR * -animation["TalkingRight"].clip.length;
			animation["TalkingRight"].weight=bufferedRightStickLR * -1.0f;
			talkWeight+=bufferedRightStickLR *  -1.0f;
		}

		if (bufferedRightStickUD >0.0f){
			animation["TalkingToHimSelf"].time=bufferedRightStickUD * animation["TalkingToHimSelf"].clip.length;
			animation["TalkingToHimSelf"].weight=bufferedRightStickUD *  1.0f;
			talkWeight+=bufferedRightStickUD  *  1.0f;
		}else{
			animation["TalkForward_copy"].time=bufferedRightStickUD * -animation["TalkForward_copy"].clip.length;
			animation["TalkForward_copy"].weight=bufferedRightStickUD * -1.0f;
			talkWeight+=bufferedRightStickUD  * - 1.0f;
		}
		
		
				
	}
	
	
	void doBlending(){
	
		//blend out old animation
		if (animation[oldAnimName].weight > 0.0f){
			animation[oldAnimName].time-=blendSpeed;
			animation[oldAnimName].weight-=blendSpeed;
		}else{
			animation[oldAnimName].time=0.0f;
			animation[oldAnimName].weight=0.0f;
		}

		
		//assign buffered Trigger to blend in animation
		if (myAnimName=="HandsOnHip_copy")
			//animation[myAnimName].time = bufferedTrigger * animation[myAnimName].clip.length;
			animation[myAnimName].time = (bufferedTrigger /2) * animation[myAnimName].clip.length;
		else if(myAnimName=="BowToBoat_copy")
			animation[myAnimName].time = bufferedTrigger * animation[myAnimName].clip.length;
		else if(myAnimName=="RaishandToBoat_copy_copy")
			animation[myAnimName].time = bufferedTrigger * animation[myAnimName].clip.length;
		else
			animation[myAnimName].time = bufferedTrigger * animation[myAnimName].clip.length;
		
		if (animation[myAnimName].time>animation[myAnimName].clip.length){
			animation[myAnimName].time=animation[myAnimName].clip.length;
		}
		
		if (animation[myAnimName].time<0.0f){
			animation[myAnimName].time=0.0f;
		}
	
		
		if (animation[myAnimName].weight>=1.0f-idleWeight-talkWeight-blendSpeed)
			animation[myAnimName].weight=1.0f-idleWeight-talkWeight;
			//animation[myAnimName].weight-=blendSpeed;
		else 
			animation[myAnimName].weight+=blendSpeed;

	}

	
	
	void callNewAnim(string newAnimName){
	
		//move to old Anim name and set to current weight
		if (newAnimName==myAnimName)
			return;
		
		oldAnimName=myAnimName;		
		animation[oldAnimName].weight = animation[myAnimName].weight;

		myAnimName=newAnimName;
		animation[myAnimName].blendMode=AnimationBlendMode.Blend;
		animation[myAnimName].layer = 2;

		animation[myAnimName].weight = 0.0f;
	}


	
	
	
	void switchAnim(){
	
		if (Input.GetButton("Button A")){
			animation["HandsOnHip_copy"].speed = 10;
			callNewAnim("HandsOnHip_copy");
		}
		
		if (Input.GetButton("Button B")){
			callNewAnim("QuietDown");
		}
		
		if (Input.GetButton("Button X")){
			callNewAnim("Idle2_copy");
			//default is idle2
		}
		
		if (Input.GetButton("Button Y")){
			callNewAnim("Pointing_copy");
		}
		
		if (Input.GetButton("Left Bumper") || Input.GetKey(KeyCode.G)){
			callNewAnim("BowToBoat_copy");
		}

		if (Input.GetButton("Right Bumper") || Input.GetKey(KeyCode.H)){
			callNewAnim("RaishandToBoat_copy_copy");
		}

	}
	
	

	
	
	
	

	void sampleAnims(){
		//always blend against idle
		animation["Idle_copy"].weight = idleWeight;
		if (animation[myAnimName].weight>1.0f-idleWeight)
			animation[myAnimName].weight=1.0f-idleWeight;
		
		//idle 
		animation["Idle_copy"].time = Time.time;

		//triggered animations
		animation[oldAnimName].enabled = true;
		animation[myAnimName].enabled = true;
		
		//talking animations
		
		animation["TalkForward_copy"].enabled=true;
		animation["TalkingToHimSelf"].enabled=true;
		animation["TalkingLeft"].enabled=true;
		animation["TalkingRight"].enabled=true;
		
		//idle animations
		
		animation["Idle_copy"].enabled = true;
		// Sample animations now.
		animation.Sample();

		
		//turn off animations
		animation[oldAnimName].enabled = false;
		animation[myAnimName].enabled = false;
		
		animation["TalkForward_copy"].enabled=false;
		animation["TalkingToHimSelf"].enabled=false;
		animation["TalkingLeft"].enabled=false;
		animation["TalkingRight"].enabled=false;
		
		animation["Idle_copy"].enabled = false;
		
		//debug

	}		
}
