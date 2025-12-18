
function button() {
    alert("Welcome")
}

function show(imagename,imagename1,imagename2,imagename3) {
            /* Access image by id and change 
            the display property to block*/
            document.getElementById(imagename)
                .style.display = "block";
            document.getElementById(imagename1)
                .style.display = "block";
            document.getElementById(imagename2)
                .style.display = "block";
            document.getElementById(imagename3)
                .style.display = "block";
            // document.getElementById('btnID')
            //     .style.display = "none";
            
}