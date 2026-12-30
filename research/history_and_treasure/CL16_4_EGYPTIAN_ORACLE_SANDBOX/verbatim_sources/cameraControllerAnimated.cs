using UnityEngine;
using System.Collections;

public class cameraControllerAnimated : MonoBehaviour {

	public AudioClip doorAudio;
	
	public AudioClip[] transitionMusic; 
	
	public Transform currentTransform;

	public string	currentAnimation;
	
	public string	scene1Animation;
	public string	scene2Animation;
	public string	scene3Animation;
	public string	scene4Animation;
	public string	scene5Animation;
	public string	scene6Animation;
	
	public GameObject leftDoor;
	public GameObject rightDoor;
	
	public Transform myTarget;
	
	public Vector3 startPosition;
	public Vector3 startRotation;

	public Vector3 startPositionLD;
	public Vector3 startRotationLD;
	public Vector3 startPositionRD;
	public Vector3 startRotationRD;
	
	CameraFade myScreenFader;
	public Color blackColor;

	// Use this for initialization
	void Start () {
	
		startPosition=transform.position;	
		startRotation=transform.eulerAngles;	
	
		startPositionLD=leftDoor.transform.position;
		startRotationLD=leftDoor.transform.eulerAngles;
		startPositionRD=rightDoor.transform.position;
		startRotationRD=rightDoor.transform.eulerAngles;
		
		myScreenFader=GetComponent<CameraFade>();
		myScreenFader.SetScreenOverlayColor(new Color(0,0,0,0));
		
		Screen.showCursor=false;
	}
	
	// Update is called once per frame
	void Update () {
	
		switchCameras();
	}
	
	void switchCameras(){
	
		if (Input.GetKey("0")){
			animation.Stop();
			transform.position=startPosition;
			transform.eulerAngles=startRotation;
		}

		if (Input.GetKey(KeyCode.F1) ||Input.GetKey("1")){
			currentAnimation=scene1Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
		}
		
		if (Input.GetKey(KeyCode.F2) ||Input.GetKey("2")){
			currentAnimation=scene2Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
		}
		
		if (Input.GetKey(KeyCode.F3) ||Input.GetKey("3")){
			currentAnimation=scene3Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
		}
		
		if (Input.GetKey(KeyCode.F4) ||Input.GetKey("4")){
			currentAnimation=scene4Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
			leftDoor.animation.Play();
			rightDoor.animation.Play();
			//doorTwo.animation.Play("twoDoorOpen");
			
			//pillar1.gameObject.renderer.enabled=false;
			//pillar2.gameObject.renderer.enabled=false;
			//pillar3.gameObject.renderer.enabled=false;
		}
		
		if (Input.GetKey(KeyCode.F5) ||Input.GetKey("5")){
			//pillar1.gameObject.renderer.enabled=true;
			//pillar2.gameObject.renderer.enabled=true;
			//pillar3.gameObject.renderer.enabled=true;
			currentAnimation=scene5Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
		}

		if (Input.GetKey(KeyCode.F6) ||Input.GetKey("6")){
			currentAnimation=scene6Animation;
			animation[currentAnimation].wrapMode=WrapMode.ClampForever;
			animation.Play(currentAnimation);
		}

		if (Input.GetKey(KeyCode.F7) || Input.GetKey("7")){
			myScreenFader.StartFade(new Color(0,0,0,1), 10.0f);
		}

		if (Input.GetKey(KeyCode.F10) || Input.GetKey("0")){
			transform.position=startPosition;
			transform.eulerAngles=startRotation;
			leftDoor.animation.Stop();
			rightDoor.animation.Stop();
			leftDoor.transform.position=startPositionLD;
			leftDoor.transform.eulerAngles=startRotationLD;
			rightDoor.transform.position=startPositionRD;
			rightDoor.transform.eulerAngles=startRotationRD;
			animation.Stop();
			myScreenFader.StartFade(new Color(0,0,0,0), 10.0f);
		}
	
	}
	
	void playSound(){
	
		audio.PlayOneShot(doorAudio);
	}
	
	void playMusic(int trans){
		audio.PlayOneShot(transitionMusic[trans],0.5f);
	}
	
}
