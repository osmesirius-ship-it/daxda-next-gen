using UnityEngine;
using System.Collections;
 
public class MoveAroundScript : MonoBehaviour {

	public AudioClip[] stepClips;

	//this one
	public string currentTransitionString="priestfromsanctuary";
	
	//selects from these
	public string transitionStringOne="priestfromsanctuary";
	public string transitionStringTwo="priesttocourtyard";
	public string transitionStringThree="priesttooutside";
	//public string transitionStringSide="priestToSide";
	//public string transitionStringSideToTwo="priestSideToTwo";
	
	//this one
	public Transform currentPriestPos;

	//selects from these!
	public Transform priestPosOne;
	public Transform priestPosTwo;
	public Transform priestPosThree;
	//public Transform priestPosSide;
	//public Transform priestPosSidetoTwo;
	
	//public string myWalkAnimName="WalkBackward_copy";
	public string myWalkAnimName="WalkBackwardEditedCopy";
	
	public bool bMoveAround = false;
	public bool bRotateToAudience =false;

	public float currentRotation;


	public Transform myBase;
	
	public float turnSpeed = 2.0f;
	public float walkSpeed = 1.0f;
	public float interpolateSpeed = 1.0f;
	
	
	public string debugString = "DEBUG!";
	public float   debugFloat = 0.0f;

	public Vector3 startPosition;
	public Vector3 startRotation;
	
	//public string isCourtyard = "no";
	
	
	// Use this for initialization
	void Start () {
		
		animation[myWalkAnimName].layer=3;
		animation[myWalkAnimName].wrapMode=WrapMode.Loop;
		animation[myWalkAnimName].weight = 0.0f;
		animation[myWalkAnimName].enabled = true;
		animation[myWalkAnimName].blendMode = AnimationBlendMode.Blend;
		
		animation["Idle1_blendCopy_copy"].layer=3;
		animation["Idle1_blendCopy_copy"].wrapMode=WrapMode.Loop;
		animation["Idle1_blendCopy_copy"].weight = 0.2f;
		animation["Idle1_blendCopy_copy"].enabled = true;
		animation["Idle1_blendCopy_copy"].blendMode = AnimationBlendMode.Blend;
		
		//priestPosOne.gameObject.active=false;
		//priestPosTwo.gameObject.active=false;
		//priestPosThree.gameObject.active=false;
		startPosition=transform.position;	
		startRotation=transform.eulerAngles;	
		
	}
	
	// Update is called once per frame
	void Update () {
		
		switchTransitions();
		
		if (bMoveAround)
			moveToPoint();
	}
	
	void LateUpdate(){
	
	

		//rotate to audience
		if (animation[currentTransitionString].time> animation[currentTransitionString].length){
			if (currentRotation<360.0f-currentPriestPos.eulerAngles.y)
				currentRotation+=10.0f * Time.deltaTime * turnSpeed;
			if (currentRotation>360.0f-currentPriestPos.eulerAngles.y)
				currentRotation-=10.0f * Time.deltaTime * turnSpeed;
		
			float rotPos=Mathf.Abs(currentPriestPos.eulerAngles.y)- Mathf.Abs(currentRotation);
			
			if (Mathf.Abs(rotPos)<10.0f * Time.deltaTime * turnSpeed){
				myBase.transform.Rotate(0.0f,currentPriestPos.eulerAngles.y,0.0f);
			}
			else{
			    myBase.transform.Rotate(0.0f,-currentRotation,0.0f);
			}
			
		}
		
		//rotate back to walk path
		else{
			if (currentRotation<0.0f)
				currentRotation+=10.0f * Time.deltaTime * turnSpeed;
			if (currentRotation>0.0f)
				currentRotation-=10.0f * Time.deltaTime * turnSpeed;
			
			if (Mathf.Abs(currentRotation)<10.0f * Time.deltaTime * turnSpeed){
				myBase.transform.Rotate(0.0f,0.0f,0.0f);
			}
			else{
			    myBase.transform.Rotate(0.0f,-currentRotation,0.0f);
			}
		}
		
	
	}
	
	void moveToPoint(){

		debugString = "moving...";
		debugFloat=animation[currentTransitionString].time;

		animation[currentTransitionString].time+=Time.deltaTime * interpolateSpeed;
		
		//blend out
		if (animation[currentTransitionString].time> animation[currentTransitionString].length){
			bMoveAround=false;
			animation.Blend(myWalkAnimName,0.0f,2.5f);
			animation.Blend("Idle1_blendCopy_copy",0.0f,5.0f);
			Debug.Log("Fading out...");
		}

	}
	
	
	void switchTransitions(){
	
		if (Input.GetKey(KeyCode.F4) || Input.GetKey("4")){
			setTransition(transitionStringOne, priestPosOne);
			animation.Blend("Idle1_blendCopy_copy",0.2f,0.01f);
			animation.Blend(myWalkAnimName,1.0f,0.3f);
		}

		if (Input.GetKey(KeyCode.F5) || Input.GetKey("5")){
			setTransition(transitionStringTwo, priestPosTwo);
			animation.Blend("Idle1_blendCopy_copy",0.2f,0.01f);
			animation.Blend(myWalkAnimName,1.0f,0.3f);
		}

		if (Input.GetKey(KeyCode.F6) || Input.GetKey("6")){
			setTransition(transitionStringThree, priestPosThree);
			animation.Blend("Idle1_blendCopy_copy",0.2f,0.01f);
			animation.Blend(myWalkAnimName,1.0f,0.3f);
		}

		if (Input.GetKey(KeyCode.F10) || Input.GetKey("0")){
			transform.position=startPosition;
			transform.eulerAngles=startRotation;
			bMoveAround=false;
			animation[currentTransitionString].weight = 0.0f;
			animation[currentTransitionString].enabled=false;
		
		}
	}
	
	void setTransition(string newTransition, Transform newPriestPos){

		//disable old transition animation
		animation[currentTransitionString].weight = 0.0f;
		animation[currentTransitionString].enabled=false;

		//switch values
		bRotateToAudience=false;
		bMoveAround=true;
		currentTransitionString=newTransition;
		currentPriestPos=newPriestPos;
		
		//enable new transition animation
		animation[currentTransitionString].layer = 2;
		animation[currentTransitionString].weight = 1.0f;
		animation[currentTransitionString].wrapMode = WrapMode.ClampForever;
		animation[currentTransitionString].blendMode=AnimationBlendMode.Blend;
		animation[currentTransitionString].enabled=true;
		animation[currentTransitionString].time=0.0f;
	}
	
	
	void stepCallBack(){

		if (animation[myWalkAnimName].weight > 0.0f){
			int step=Random.Range(0, 7);
			audio.PlayOneShot(stepClips[step],0.015f);	
		}
	}

	
}
