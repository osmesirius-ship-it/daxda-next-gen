using UnityEngine;
using System.Collections;

public class BoatControl : MonoBehaviour {

	public AudioClip[] stepClips;
	public AudioClip[] boatAnimSounds;
	
	bool bPlayingBoatAnim=false;
	// Use this for checking if the boat is in Sanctuary;
	public string inSanctuary="yes";
	
	
	// Use this for initialization
	void Start () {
	
	}
	
	void Update() {
		if (Input.GetKey(KeyCode.F4) || Input.GetKey("4")){
			inSanctuary="yes";
		}
		if (Input.GetKey(KeyCode.F5) || Input.GetKey("5")){
			inSanctuary="no";
		}
	}
	// Update is called once per frame
	void LateUpdate () {
			
		if (animation["Aproove_Step_copy"].time>5.5f){
			animation.CrossFadeQueued("Idle_copy", 0.3f, QueueMode.PlayNow);
		}
		if (animation["DisAproove_Step_copy"].time>5.5f){
			animation.CrossFadeQueued("Idle_copy", 0.3f, QueueMode.PlayNow);
		}
		if (animation["Selection_Left_copy"].time>19.0f){
			animation.CrossFadeQueued("Idle_copy", 0.5f, QueueMode.PlayNow);
		}
		if (animation["Selection_Right_copy_copy"].time>21.0f){
			animation.CrossFadeQueued("Idle_copy", 0.5f, QueueMode.PlayNow);
		}
		if (animation["SelectionCourtyard_Right"].time>21.0f){
			animation.CrossFadeQueued("Idle_copy", 0.5f, QueueMode.PlayNow);
		}
			
		if (inSanctuary=="yes"){
			//use Boat Animation for Sanctuary
			switchAnim();
		}
		else if (inSanctuary=="no"){
			switchAnimCourtyard();
		}
	}
	
	void switchAnim(){
	//these need to be switched to the D-Pad
			
			if (Input.GetAxis("upDownDigital")>0.0f){
				animation.CrossFade("Aproove_Step_copy",0.3f);
				int step=Random.Range(0, 2);
				audio.PlayOneShot(boatAnimSounds[step+3]);				
			}

			if (Input.GetAxis("upDownDigital")<0.0f){
				animation.CrossFade("DisAproove_Step_copy",0.3f);
				int step=Random.Range(0, 2);
				audio.PlayOneShot(boatAnimSounds[step]);				
			}
		
			if (Input.GetAxis("leftRightDigital")>0.0f){
				animation.CrossFade("Selection_Right_copy_copy",0.3f);
				//int step=Random.Range(0, 5);
				//audio.PlayOneShot(boatAnimSounds[step]);				
			}
	
			if (Input.GetAxis("leftRightDigital")<0.0f){
				animation.CrossFade("Selection_Left_copy",0.3f);
				//int step=Random.Range(0, 5);
				//audio.PlayOneShot(boatAnimSounds[step]);				
			}
	}
	
	void switchAnimCourtyard(){
	
			if (Input.GetAxis("upDownDigital")>0.0f){
				animation.CrossFade("Aproove_Step_copy",0.3f);
				int step=Random.Range(0, 2);
				audio.PlayOneShot(boatAnimSounds[step+3]);				
			}

			if (Input.GetAxis("upDownDigital")<0.0f){
				animation.CrossFade("DisAproove_Step_copy",0.3f);
				int step=Random.Range(0, 2);
				audio.PlayOneShot(boatAnimSounds[step]);				
			}
		
			if (Input.GetAxis("leftRightDigital")>0.0f){
				animation.CrossFade("SelectionCourtyard_Right",0.3f);
				//int step=Random.Range(0, 5);
				//audio.PlayOneShot(boatAnimSounds[step]);				
			}
	
			if (Input.GetAxis("leftRightDigital")<0.0f){
				animation.CrossFade("Selection_Left_copy",0.3f);
				//int step=Random.Range(0, 5);
				//audio.PlayOneShot(boatAnimSounds[step]);				
			}
	}
	
	void bcStepCallBack(){
		
		int step=Random.Range(0, 7);
		audio.PlayOneShot(stepClips[step],0.015f);	
		Debug.Log("boatControl!");
	}
}
