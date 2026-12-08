function submitApplication(e) {
    e.preventDefault(); // You can ignore this; prevents the default form submission!
    // TODO: Alert the user of the job that they applied for!
    let choice;
    const radios = document.getElementsByName('job');
    for (const radio of radios) {
        if (radio.checked) {
            choice = radio.value;
            break;
        }
    }
    if (choice === undefined) {
        alert("Please select a job!");
    }
    else {
        alert("Thank you for applying to be a " + choice + "!");
    }
}

document.getElementById("job-apply").addEventListener("click", submitApplication);