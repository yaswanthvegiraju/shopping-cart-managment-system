
document.querySelector('#inc').addEventListener('click',display)
document.querySelector("#dec").addEventListener('click',display)

function display(event){
    let txtbox;
    txtbox = document.querySelector('#qty');
    if(event.target.innerText == '+'){
        txtbox.value = parseInt(txtbox.value)+1;

    }
    if(event.target.innerText == '-'){
        if (parseInt(txtbox.value)> 1){
            txtbox.value= parseInt(txtbox.value)-1;
        }
    }
    event.preventDefault();
}
     

