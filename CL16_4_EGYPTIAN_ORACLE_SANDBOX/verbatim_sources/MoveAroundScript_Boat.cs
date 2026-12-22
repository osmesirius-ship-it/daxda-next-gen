using UnityEngine;
using System.Collections;

public class MoveAroundScript_Boat : MonoBehaviour {

	public AudioClip[] stepClips;
	//this one
	public string currentTransitionString="boatFromSanctuary";
	
	//selects from these
	public string transitionStringOne="boatFromSanctuary";
	public string transitionStringTwo="boatToCourtyard";
	public string transitionStringThree="boattooutside";

	//this one
	public Transform currentBoatPos;

	//selects from these!
	public Transform boatPosOne;
	public Transform boatPosTwo;
	public Transform boatPosThree;

	
	public string myWalkAnimName="Walkforward_copy_copy";
	
	public bool bMoveAround = false;

	public float walkSpeed = 1.0f;
	public float interpolateSpeed = 1.0f;
	
	
	public string debugString = "DEBUG!";
	public float   debugFloat = 0.0f;

	public Vector3 startPosition;
	public Vector3 startRotation;
	
	
	// Use this for initialization
	void Start () {
		
		animation[myWalkAnimName].wrapMode=WrapMode.Loop;
		animation[myWalkAnimName].weight = 1.0f;
		animation[myWalkAnimName].enabled=false;
		startPosition=transform.position;	
		startRotation=transform.eulerAngles;	
		
	}
	
	// Update is called once per frame
	void Update () {
	
		switchTransitions();
		
		if (bMoveAround)
			moveToPoint();
	
	}
	
	void LateUpdate(){}
	
	void moveToPoint(){

		debugString = "moving...";
		debugFloat=animation[currentTransitionString].time;

		animation[currentTransitionString].time+=Time.deltaTime * interpolateSpeed;
		
		//blend out
		if (animation[currentTransitionString].time> animation[currentTransitionString].length){
			bMoveAround=false;
			animation.Blend(myWalkAnimName,0.0f,0.3f);
		}
	}
	
	
	void switchTransitions(){
	
		if (Input.GetKey(KeyCode.F4) || Input.GetKey("4")){
			animation[myWalkAnimName].enabled=true;
			setTransition(transitionStringOne, boatPosOne);
			animation.Blend(myWalkAnimName,1.0f,0.3f);
		}

		if (Input.GetKey(KeyCode.F5) || Input.GetKey("5")){
			setTransition(transitionStringTwo, boatPosTwo);
			animation.Blend(myWalkAnimName,1.0f,0.3f);
		}

		if (Input.GetKey(KeyCode.F6) || Input.GetKey("6")){
			setTransition(transitionStringThree, boatPosThree);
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
	
	void setTransition(string newTransition, Transform newBoatPos){

		//disable old transition animation
		animation[currentTransitionString].weight = 0.0f;
		animation[currentTransitionString].enabled=false;

		//switch values
		//bRotateToAudience=false;
		bMoveAround=true;
		currentTransitionString=newTransition;
		currentBoatPos=newBoatPos;
		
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
			Debug.Log(step);
		}
	}
}
