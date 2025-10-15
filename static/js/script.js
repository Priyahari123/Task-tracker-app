$(document).ready(function(){

    // Add or Update Task
    $("#taskForm").submit(function(e){
        e.preventDefault();

        const formData = new FormData(this);
        const id = $("#task_id").val();
        const url = id ? "/update_task" : "/add_task";

        $.ajax({
            url: url,
            method: "POST",
            data: formData,
            processData: false,
            contentType: false,
            success: function(response){
                console.log(response['message'])
                location.reload();
            }
        });
    });

    // Edit Button Click
    $(".edit-btn").click(function(){
        $("#task_id").val($(this).data("id"));
        $("#title").val($(this).data("title"));
        $("#description").val($(this).data("desc"));
        $("#status").val($(this).data("status"));
        $("#saveBtn").text("Update Task").removeClass("btn-success").addClass("btn-warning");
    });

    // Delete Task
    $(".delete-btn").click(function(){
        const id = $(this).data("id");
        const formData = new FormData();
        formData.append("id", id);

        $.ajax({
            url: "/delete_task",
            method: "POST",
            data: formData,
            processData: false,
            contentType: false,
            success: function(){
                location.reload();
            }
        });
    });
});
